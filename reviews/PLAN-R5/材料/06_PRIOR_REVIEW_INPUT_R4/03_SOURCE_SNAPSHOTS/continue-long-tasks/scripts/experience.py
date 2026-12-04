#!/usr/bin/env python3
"""Validate and retrieve experience data; never execute it or change skill rules.

An explicit ``any`` scope needs a cross-scope reason in applicability, reviewed
by the caller. Evidence truth and causal support also require human/agent review.
Existing lock files are never stolen; only our own lock is released on exit.
"""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import sys
import tempfile


LIMITS = {"record_id": 160, "issue_key": 160, "task_kind": 80,
          "environment": 160, "symptom": 2000, "action": 2000,
          "outcome": 2000, "applicability": 2000, "exclusions": 2000,
          "proposal": 2000, "core_version": 80, "corrects": 160}
FIELDS = set(LIMITS) | {"evidence", "cause", "validation", "tags"}
QUERY_BYTES = 12000


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value, name, limit=2000, empty=False):
    require(isinstance(value, str), f"{name}: expected text")
    require(len(value) <= limit, f"{name}: exceeds {limit} characters")
    require(empty or bool(value.strip()), f"{name}: must not be empty")
    require("\x00" not in value, f"{name}: NUL is not allowed")


def strings(value, name, limit=10, item_limit=1000, nonempty=False):
    require(isinstance(value, list), f"{name}: expected list")
    require(len(value) <= limit and (value or not nonempty),
            f"{name}: expected {'1' if nonempty else '0'}..{limit} entries")
    for item in value:
        text(item, name, item_limit)
    require(len(value) == len(set(value)), f"{name}: duplicate entries")


def validate_record(record):
    require(isinstance(record, dict) and set(record) == FIELDS,
            "record: missing or unknown fields")
    for key, limit in LIMITS.items():
        text(record[key], key, limit, key in {"proposal", "corrects"})
    strings(record["evidence"], "evidence", nonempty=True)
    strings(record["tags"], "tags", 20, 80)
    cause, validation = record["cause"], record["validation"]
    require(isinstance(cause, dict) and set(cause) == {"status", "text"},
            "cause: expected status and text")
    require(cause["status"] in ("unknown", "hypothesis", "supported"),
            "cause.status: expected unknown, hypothesis or supported")
    text(cause["text"], "cause.text")
    require(isinstance(validation, dict) and set(validation) == {"status", "evidence"},
            "validation: expected status and evidence")
    require(validation["status"] in ("untried", "supported", "contradicted"),
            "validation.status: expected untried, supported or contradicted")
    strings(validation["evidence"], "validation.evidence",
            nonempty=validation["status"] == "supported")
    require(len(json.dumps(record, ensure_ascii=False)) <= 18000,
            "record: exceeds 18000 characters; reference source material instead")


def unique_records(records):
    require(isinstance(records, list), "records: expected list")
    result = {}
    for record in records:
        validate_record(record)
        rid = record["record_id"]
        require(rid not in result or result[rid] == record,
                f"record_id conflict: {rid}; preserve both sources for review")
        result[rid] = record
    return result


def validate_graph(records):
    corrected_by = {}
    for rid, record in records.items():
        old = record["corrects"]
        if not old:
            continue
        require(old in records, f"{rid}: corrects missing record {old}")
        require(all(record[k] == records[old][k]
                    for k in ("issue_key", "task_kind", "environment")),
                f"{rid}: correction must keep issue_key and scope")
        require(old not in corrected_by, f"correction branch conflict at {old}")
        corrected_by[old] = rid
    done = set()
    for rid in records:
        trail = set()
        while rid and rid not in done:
            require(rid not in trail, f"correction cycle at {rid}")
            trail.add(rid)
            rid = records[rid]["corrects"]
        done.update(trail)
    return corrected_by


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path, max_bytes=32 * 1024 * 1024):
    with Path(path).open("rb") as handle:
        raw = handle.read(max_bytes + 1)
    require(len(raw) <= max_bytes, f"{path}: input exceeds size limit")
    return json.loads(raw, object_pairs_hook=unique_keys,
                      parse_constant=lambda value: require(False, f"invalid JSON: {value}"))


def read_store(path, graph=True):
    data = read_json(path)
    require(isinstance(data, dict) and set(data) == {"schema_version", "records"},
            "store: expected schema_version and records")
    require(type(data["schema_version"]) is int and data["schema_version"] == 1,
            "store: unsupported schema_version")
    records = unique_records(data["records"])
    if graph:
        validate_graph(records)
    return records


@contextmanager
def locked(store):
    lock = Path(str(store) + ".lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise ValueError(f"store locked: {lock}; inspect the owner before manual recovery") from None
    identity = os.fstat(fd)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(f"pid={os.getpid()}\n")
        yield
    finally:
        # Never remove a replacement lock created by another owner.
        if lock.exists() and os.path.samestat(identity, lock.stat()):
            lock.unlink()


def atomic_write(store, records):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=store.parent,
                                         prefix=f".{store.name}.", delete=False) as handle:
            temporary = Path(handle.name)
            json.dump({"schema_version": 1, "records": list(records.values())}, handle,
                      ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, store.stat().st_mode & 0o777)
        os.replace(temporary, store)
        if os.name != "nt":
            fd = os.open(store.parent, os.O_RDONLY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def update(args, store):
    if args.command == "record":
        entry = read_json(args.entry, 100000)
        validate_record(entry)
        incoming = {entry["record_id"]: entry}
    else:
        # References may resolve against the destination; validate the combined graph.
        incoming = read_store(args.incoming, graph=False)
    with locked(store):
        current = read_store(store)
        combined = unique_records(list(current.values()) + list(incoming.values()))
        validate_graph(combined)
        added = len(combined) - len(current)
        if added:
            atomic_write(store, combined)
    return {"status": "updated" if added else "unchanged", "added": added,
            "records": len(combined)}


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2)


def excerpt(value, limit=180):
    raw = value.encode("utf-8")
    return value if len(raw) <= limit else raw[:limit - 3].decode("utf-8", "ignore") + "…"


def summary(record, args):
    result = {"record_id": record["record_id"], "scope_match": {
        key: "exact" if record[key] == getattr(args, key) else "any"
        for key in ("task_kind", "environment")}}
    for key in ("action", "outcome", "applicability", "exclusions"):
        result[key + "_excerpt"] = excerpt(record[key])
    result["cause"] = {"status": record["cause"]["status"],
                       "text_excerpt": excerpt(record["cause"]["text"])}
    for key, source in (("observation", record), ("validation", record["validation"])):
        result[key] = {"evidence_excerpt": [excerpt(v) for v in source["evidence"][:1]],
                       "evidence_count": len(source["evidence"])}
    result["validation"]["status"] = record["validation"]["status"]
    return result


def query(args, records):
    corrected = validate_graph(records)
    tags = set()
    if args.tags:
        for tag in args.tags.split(","):
            text(tag.strip(), "query tag", 80)
            tags.add(tag.strip())
    matches = [r for rid, r in records.items() if rid not in corrected
               and r["task_kind"] in (args.task_kind, "any")
               and r["environment"] in (args.environment, "any")
               and tags.issubset(r["tags"])]
    def score(record):
        return int(record["task_kind"] == args.task_kind) + int(record["environment"] == args.environment)
    groups = {}
    for record in sorted(matches, key=lambda r: (-score(r), r["issue_key"], r["record_id"])):
        groups.setdefault(record["issue_key"], []).append(record)
    result = {"scope": {"task_kind": args.task_kind, "environment": args.environment},
              "summary_only": True, "groups": [], "matched_groups": len(groups),
              "omitted_groups": len(groups)}
    def conclusion(record):
        return (record["cause"]["status"], record["cause"]["text"],
                record["outcome"], record["validation"]["status"])
    for key, values in list(groups.items())[:args.limit]:
        chosen = values[:1]
        if len(values) > 1:
            chosen.append(next((r for r in values[1:] if conclusion(r) != conclusion(values[0])), values[1]))
        omitted = [r for r in values if r not in chosen]
        alternatives = {conclusion(r) for r in values}
        group = {"issue_key": key, "active_count": len(values), "omitted_count": len(omitted),
                 "distinct_conclusion_count": len(alternatives),
                 "has_other_conclusions": bool(alternatives - {conclusion(r) for r in chosen}),
                 "omitted_record_ids": [r["record_id"] for r in omitted[:5]],
                 "records": [summary(r, args) for r in chosen]}
        result["groups"].append(group)
        result["omitted_groups"] = len(groups) - len(result["groups"])
        if len((encode(result) + "\n").encode("utf-8")) > QUERY_BYTES:
            result["groups"].pop()
            result["omitted_groups"] += 1
            break
    return result


def scopes(records):
    corrected = validate_graph(records)
    counts = {}
    for rid, record in records.items():
        if rid not in corrected:
            key = (record["task_kind"], record["environment"])
            counts[key] = counts.get(key, 0) + 1
    items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return {"scopes": [{"task_kind": key[0], "environment": key[1],
                        "active_records": count} for key, count in items[:20]],
            "omitted_scopes": max(0, len(items) - 20)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("record", "merge", "query", "get", "scopes"):
        command = sub.add_parser(name)
        command.add_argument("--store", required=True, type=Path)
        if name == "record":
            command.add_argument("--entry", required=True, type=Path)
        elif name == "merge":
            command.add_argument("--incoming", required=True, type=Path)
        elif name == "get":
            command.add_argument("--record-id", required=True)
        elif name == "query":
            command.add_argument("--task-kind", required=True)
            command.add_argument("--environment", required=True)
            command.add_argument("--tags", help="Comma-separated tags; all must match")
            command.add_argument("--limit", type=int, choices=range(1, 6), default=3)
    args = parser.parse_args()
    try:
        store = args.store.resolve(strict=True)
        require(store.is_file(), "store must be an existing JSON file")
        if args.command in ("record", "merge"):
            result = update(args, store)
        else:
            records = read_store(store)
            if args.command == "scopes":
                result = scopes(records)
            elif args.command == "query":
                text(args.task_kind, "task-kind", 80)
                text(args.environment, "environment", 160)
                result = query(args, records)
            else:
                require(args.record_id in records, f"record not found: {args.record_id}")
                result = {"record": records[args.record_id],
                          "corrected_by": validate_graph(records).get(args.record_id)}
        print(encode(result))
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    main()
