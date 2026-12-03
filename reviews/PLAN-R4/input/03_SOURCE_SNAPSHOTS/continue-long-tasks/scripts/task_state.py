#!/usr/bin/env python3
"""Store a sequential coordinator's state; never run or verify its work."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from uuid import uuid4

ACTIVE = {"dispatching", "running", "uncertain", "awaiting-evidence"}
OUTCOMES = {"completed", "needs_fix", "blocked", "failed", "uncertain"}
ATTEMPT_STATES = ACTIVE | OUTCOMES | {"not-started"}


class StateError(Exception):
    pass


class JsonParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps({"error": message}), file=sys.stderr)
        self.exit(2)


def require(condition, message):
    if not condition:
        raise StateError(message)


def string(value, label):
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected nonempty string")
    return value


def strings(value, label, unique=False):
    require(isinstance(value, list), f"{label}: expected array")
    for item in value:
        string(item, label)
    require(not unique or len(value) == len(set(value)), f"{label}: duplicate values")
    return value


def now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def read_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def validate_plan(plan):
    require(isinstance(plan, dict), "plan: expected object")
    for key in ("task_id", "goal", "core_version", "plan_ref"):
        string(plan.get(key), f"plan.{key}")
    for key in ("constraints", "authorization"):
        strings(plan.get(key), f"plan.{key}")
    require(isinstance(plan.get("runtime"), dict), "plan.runtime: expected object")
    budgets = plan.get("budgets")
    require(isinstance(budgets, dict), "plan.budgets: expected object")
    limit = budgets.get("max_attempts_per_batch")
    require(type(limit) is int and limit > 0, "max_attempts_per_batch: expected positive integer")
    batches = plan.get("batches")
    require(isinstance(batches, list) and batches, "plan.batches: expected nonempty array")
    ids, deps = set(), {}
    for batch in batches:
        require(isinstance(batch, dict), "batch: expected object")
        bid = string(batch.get("id"), "batch.id")
        require(bid not in ids, f"duplicate batch id: {bid}")
        ids.add(bid)
        string(batch.get("objective"), f"{bid}.objective")
        for key in ("inputs", "outputs", "depends_on"):
            strings(batch.get(key), f"{bid}.{key}", unique=key == "depends_on")
        deps[bid] = set(batch["depends_on"])
        criteria = batch.get("criteria")
        require(isinstance(criteria, list) and criteria, f"{bid}.criteria: expected nonempty array")
        criterion_ids = set()
        for criterion in criteria:
            require(isinstance(criterion, dict), f"{bid}.criterion: expected object")
            cid = string(criterion.get("id"), f"{bid}.criterion.id")
            require(cid not in criterion_ids, f"{bid}: duplicate criterion id: {cid}")
            criterion_ids.add(cid)
            string(criterion.get("text"), f"{bid}.{cid}.text")
    require(all(value <= ids for value in deps.values()), "plan: dependency names an unknown batch")
    remaining = dict(deps)
    while remaining:
        ready = {bid for bid, values in remaining.items() if not values}
        require(ready, "plan: dependency cycle")
        remaining = {bid: values - ready for bid, values in remaining.items() if bid not in ready}
    return plan


def load_state(path):
    state = read_json(path)
    require(isinstance(state, dict) and state.get("schema_version") == 1, "unsupported state schema")
    require(type(state.get("revision")) is int and state["revision"] >= 0, "invalid state revision")
    plan = validate_plan(state.get("plan"))
    batches = state.get("batches")
    require(isinstance(batches, dict) and set(batches) == {b["id"] for b in plan["batches"]},
            "state batch ids do not match plan")
    seen, active = set(), 0
    for bid, batch in batches.items():
        require(isinstance(batch, dict) and isinstance(batch.get("attempts"), list), f"invalid state batch: {bid}")
        attempts = batch["attempts"]
        require(len(attempts) <= plan["budgets"]["max_attempts_per_batch"], f"{bid}: attempt budget exceeded")
        for attempt in attempts:
            require(isinstance(attempt, dict), f"{bid}: invalid attempt")
            aid = string(attempt.get("id"), "attempt.id")
            require(aid not in seen and attempt.get("dispatch_key") == aid, "invalid or duplicate dispatch key")
            seen.add(aid)
            require(isinstance(attempt.get("status"), str) and attempt["status"] in ATTEMPT_STATES,
                    f"{aid}: invalid attempt status")
            require(isinstance(attempt.get("resolutions"), list), f"{aid}: invalid resolutions")
            require(type(attempt.get("receipt_open")) is bool and isinstance(attempt.get("receipts"), list),
                    f"{aid}: invalid receipt history")
            for record in attempt["receipts"]:
                require(isinstance(record, dict), f"{aid}: invalid receipt record")
                validate_receipt(record.get("receipt"), state, bid, attempt)
                require(record.get("digest") == digest(record["receipt"]), f"{aid}: receipt digest mismatch")
            receipts = attempt["receipts"]
            require(attempt["receipt_open"] == (attempt["status"] in {"dispatching", "running", "awaiting-evidence"}),
                    f"{aid}: inconsistent receipt slot")
            completed = bool(receipts) and receipts[-1]["receipt"]["status"] == "completed"
            require((attempt["status"] == "completed") == completed, f"{aid}: completed status requires final completed receipt")
            require(not any(r["receipt"]["status"] == "completed" for r in receipts[:-1]),
                    f"{aid}: completed receipt is terminal")
        require(all(a["status"] in {"failed", "needs_fix", "not-started"} for a in attempts[:-1]),
                f"{bid}: earlier attempt is not terminal")
        expected = attempts[-1]["status"] if attempts else "pending"
        expected = "pending" if expected == "not-started" else expected
        require(batch.get("status") == expected, f"{bid}: inconsistent state status")
        active += batch["status"] in ACTIVE
    require(active <= 1, "state has more than one active batch")
    for spec in plan["batches"]:
        require(not batches[spec["id"]]["attempts"] or
                all(batches[dep]["status"] == "completed" for dep in spec["depends_on"]),
                f"{spec['id']}: attempted batch has unmet dependencies")
    return state


@contextmanager
def write_lock(path):
    lock = path.with_name(path.name + ".lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise StateError(f"write lock exists: {lock}; verify no writer is active before manually removing it") from None
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump({"pid": os.getpid(), "created_at": now()}, handle)
            handle.flush()
            os.fsync(handle.fileno())
        yield
    finally:
        lock.unlink()


def atomic_write(path, state):
    fd, temporary = tempfile.mkstemp(prefix="." + path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(state, handle, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        if os.name == "posix":
            directory = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def current_attempt(state, aid):
    for bid, batch in state["batches"].items():
        if any(attempt["id"] == aid for attempt in batch["attempts"]):
            require(batch["attempts"][-1]["id"] == aid, f"old attempt rejected: {aid}")
            return bid, batch, batch["attempts"][-1]
    raise StateError(f"unknown attempt: {aid}")


def validate_receipt(receipt, state, bid, attempt):
    require(isinstance(receipt, dict), "receipt: expected object")
    require(receipt.get("task_id") == state["plan"]["task_id"], "receipt task_id mismatch")
    require(receipt.get("batch_id") == bid, "receipt batch_id mismatch")
    require(receipt.get("attempt_id") == attempt["id"], "receipt attempt_id mismatch")
    status = receipt.get("status")
    require(isinstance(status, str) and status in OUTCOMES, "receipt: invalid status")
    for key in ("summary", "next_action"):
        string(receipt.get(key), f"receipt.{key}")
    artifacts = strings(receipt.get("artifacts"), "receipt.artifacts")
    require(isinstance(receipt.get("side_effects"), list), "receipt.side_effects: expected array")
    checks = receipt.get("checks")
    require(isinstance(checks, list), "receipt.checks: expected array")
    batch_plan = next(batch for batch in state["plan"]["batches"] if batch["id"] == bid)
    expected, seen = {criterion["id"] for criterion in batch_plan["criteria"]}, set()
    for check in checks:
        require(isinstance(check, dict), "receipt.check: expected object")
        cid = string(check.get("id"), "check.id")
        require(cid in expected and cid not in seen, f"unknown or duplicate criterion: {cid}")
        seen.add(cid)
        require(isinstance(check.get("result"), str) and check["result"] in {"pass", "fail", "unknown"},
                f"{cid}: invalid check result")
        require(isinstance(check.get("evidence"), str), f"{cid}.evidence: expected string")
    if status == "completed":
        require(artifacts, "completed requires nonempty artifact references")
        require(seen == expected, "completed requires exactly the original criterion ids")
        require(all(check["result"] == "pass" and check["evidence"].strip() for check in checks),
                "completed requires every criterion to pass with nonempty evidence")


def mutate(args, state):
    plan, batches = state["plan"], state["batches"]
    if args.command == "claim":
        require(args.batch in batches, f"unknown batch: {args.batch}")
        batch = batches[args.batch]
        require(not any(b["status"] in ACTIVE for b in batches.values()), "active or uncertain attempt blocks dispatch")
        require(batch["status"] in {"pending", "failed", "needs_fix"}, f"batch is {batch['status']}; cannot claim")
        spec = next(b for b in plan["batches"] if b["id"] == args.batch)
        require(all(batches[dep]["status"] == "completed" for dep in spec["depends_on"]), "dependencies are not completed")
        require(len(batch["attempts"]) < plan["budgets"]["max_attempts_per_batch"], "attempt budget exhausted")
        if batch["attempts"]:
            evidence = string(args.evidence, "retry --evidence")
            require(evidence not in [a.get("retry_evidence") for a in batch["attempts"]], "retry evidence repeats an earlier claim")
        elif args.evidence is not None:
            string(args.evidence, "--evidence")
        aid = str(uuid4())
        attempt = {"id": aid, "dispatch_key": aid, "status": "dispatching", "claimed_at": now(),
                   "retry_evidence": args.evidence, "resolutions": [], "receipts": [], "receipt_open": True}
        batch["attempts"].append(attempt)
        batch["status"] = "dispatching"
        return {"batch_id": args.batch, "attempt_id": aid, "dispatch_key": aid, "status": "dispatching",
                "attempt_number": len(batch["attempts"]), "attempt_limit": plan["budgets"]["max_attempts_per_batch"]}, True
    receipt = read_json(args.receipt) if args.command == "finish" else None
    if args.command == "finish":
        require(isinstance(receipt, dict), "receipt: expected object")
    aid = receipt.get("attempt_id") if receipt is not None else args.attempt
    string(aid, "attempt_id")
    bid, batch, attempt = current_attempt(state, aid)
    result = {"batch_id": bid, "attempt_id": aid}
    if args.command == "bind":
        string(args.worker, "--worker")
        if attempt["status"] == "running" and attempt.get("worker") == args.worker:
            return dict(result, status="running", worker=args.worker, idempotent=True), False
        require(attempt["status"] == "dispatching", "bind requires dispatching; use resolve for reconciliation")
        attempt.update(status="running", worker=args.worker, bound_at=now())
    elif args.command == "finish":
        validate_receipt(receipt, state, bid, attempt)
        if any(receipt == record["receipt"] for record in attempt["receipts"]):
            return dict(result, status=batch["status"], idempotent=True), False
        require(attempt["receipt_open"], "conflicting receipt rejected; reconcile explicitly with resolve awaiting-evidence")
        require(attempt["status"] in {"dispatching", "running", "awaiting-evidence"},
                "finish requires dispatching, running or awaiting-evidence")
        recorded_at = now()
        attempt["receipts"].append({"receipt": receipt, "digest": digest(receipt), "recorded_at": recorded_at})
        attempt.update(status=receipt["status"], receipt_open=False, finished_at=recorded_at)
    elif args.command == "resolve":
        string(args.evidence, "--evidence")
        require(attempt["status"] != "completed", "completed attempt cannot be reconciled")
        if args.outcome in ACTIVE:
            require(not any(b["status"] in ACTIVE for key, b in batches.items() if key != bid),
                    "another active attempt blocks reconciliation to active state")
        if args.outcome == "running":
            string(args.worker, "running --worker")
            require(not attempt["receipts"], "receipt already exists; use resolve awaiting-evidence to inspect existing work")
        if args.worker is not None:
            string(args.worker, "--worker")
            attempt["worker"] = args.worker
        attempt["resolutions"].append({"outcome": args.outcome, "evidence": args.evidence,
                                       "worker": args.worker, "recorded_at": now()})
        attempt["status"] = args.outcome
        attempt["receipt_open"] = args.outcome in {"running", "awaiting-evidence"}
    batch["status"] = "pending" if attempt["status"] == "not-started" else attempt["status"]
    return dict(result, status=batch["status"]), True


def brief(state, path):
    plan, batches = state["plan"], state["batches"]
    eligible = [] if any(b["status"] in ACTIVE for b in batches.values()) else [
        b["id"] for b in plan["batches"]
        if batches[b["id"]]["status"] in {"pending", "failed", "needs_fix"}
        and len(batches[b["id"]]["attempts"]) < plan["budgets"]["max_attempts_per_batch"]
        and all(batches[dep]["status"] == "completed" for dep in b["depends_on"])]
    return {"state_path": str(path), "task_id": plan["task_id"], "goal": plan["goal"],
            "plan_ref": plan["plan_ref"], "core_version": plan["core_version"],
            "constraints": plan["constraints"], "authorization": plan["authorization"], "next_eligible": eligible,
            "revision": state["revision"], "batches": [
                {"id": bid, "status": batch["status"], "attempt_count": len(batch["attempts"]),
                 "attempt_id": batch["attempts"][-1]["id"] if batch["attempts"] else None}
                for bid, batch in state["batches"].items()]}


def parser():
    root = JsonParser(description="Atomic task state and transition validation only. No background run, scheduler, worker launch, or semantic evidence check.",
                                   epilog="JSON on stdout; errors are JSON on stderr (exit 2). Receipt history is immutable; resolve awaiting-evidence explicitly reopens completion. Inspect real artifacts before submitting completed. Never blindly delete a lock.")
    sub = root.add_subparsers(dest="command", required=True)
    for name in ("init", "show", "claim", "bind", "finish", "resolve"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--state", required=True, type=Path)
        if name == "init":
            cmd.add_argument("--plan", required=True, type=Path)
        elif name == "show":
            cmd.add_argument("--brief", action="store_true")
        elif name == "claim":
            cmd.add_argument("--batch", required=True)
            cmd.add_argument("--evidence", help="New coordinator cause/evidence; required for each retry, distinct from earlier claim evidence")
        elif name in {"bind", "resolve"}:
            cmd.add_argument("--attempt", required=True)
            cmd.add_argument("--worker", required=name == "bind")
            if name == "resolve":
                cmd.add_argument("--outcome", required=True, choices=("not-started", "failed", "blocked", "running", "awaiting-evidence"))
                cmd.add_argument("--evidence", required=True)
        elif name == "finish":
            cmd.add_argument("--receipt", required=True, type=Path)
    return root


def main():
    args = parser().parse_args()
    try:
        path = args.state.expanduser().resolve()
        if args.command == "show":
            state = load_state(path)
            result = brief(state, path) if args.brief else dict(state, state_path=str(path))
        else:
            if args.command == "init":
                path.parent.mkdir(parents=True, exist_ok=True)
            with write_lock(path):
                if args.command == "init":
                    require(not path.exists(), "state already exists; init refuses overwrite")
                    plan = validate_plan(read_json(args.plan))
                    state = {"schema_version": 1, "revision": 0, "created_at": now(), "updated_at": now(),
                             "plan": plan, "batches": {b["id"]: {"status": "pending", "attempts": []} for b in plan["batches"]}}
                    atomic_write(path, state)
                    result = brief(state, path)
                else:
                    state = load_state(path)
                    result, changed = mutate(args, state)
                    if changed:
                        state["revision"] += 1
                        state["updated_at"] = now()
                        atomic_write(path, state)
                    result.update(state_path=str(path), task_id=state["plan"]["task_id"], revision=state["revision"])
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, allow_nan=False))
        return 0
    except (StateError, OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
