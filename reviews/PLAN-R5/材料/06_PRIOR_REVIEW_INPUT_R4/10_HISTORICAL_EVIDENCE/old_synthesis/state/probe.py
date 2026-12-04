#!/usr/bin/env python3
"""Independent CLI observations of the reviewed 1.0 snapshot.

Only an explicitly supplied, new directory under this script's directory is
written. There is no host agent, network, installed-skill mutation, or access to
the real experience store. Assertions confirm current behavior, including gaps.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

BASE = Path(__file__).resolve().parent
SCRIPT = BASE / "snapshot" / "task_state.py"
EXPECTED = "4df596e54c1f1ba3291547f757a9c2528cf57242e8cc4d6610490bfa5c6692e2"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    out = args.output.resolve()
    assert out.is_relative_to(BASE), "Output must remain inside the review directory"
    assert not out.exists(), "Existing evidence is never overwritten"
    assert sha(SCRIPT) == EXPECTED, "Snapshot differs from the read source"
    out.mkdir()
    calls, observations = [], []

    def run(*items):
        cmd = [sys.executable, str(SCRIPT)] + list(map(str, items))
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        record = {"command": cmd, "returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}
        calls.append(record)
        write(out / "commands.json", calls)
        obj = json.loads(p.stdout) if p.stdout.lstrip().startswith("{") else None
        return p.returncode, obj, p.stderr

    def case(name, dependent=False):
        folder = out / name
        folder.mkdir()
        plan = {
            "task_id": name, "goal": "Synthetic state review only",
            "core_version": "1.0", "plan_ref": str(folder / "plan.json"),
            "constraints": ["No real workers or external effects"],
            "authorization": ["Write this isolated fixture directory"],
            "runtime": {"mode": "synthetic-only", "state_store": str(folder / "state.json")},
            "budgets": {"max_attempts_per_batch": 3},
            "batches": [
                {"id": bid, "objective": "Synthetic " + bid, "inputs": [],
                 "outputs": [str(folder / (bid + ".txt"))],
                 "depends_on": ["A"] if dependent and bid == "B" else [],
                 "criteria": [{"id": "C1", "text": "Synthetic structure only"}]}
                for bid in ("A", "B")
            ],
        }
        write(folder / "plan.json", plan)
        state = folder / "state.json"
        assert run("init", "--state", state, "--plan", folder / "plan.json")[0] == 0
        return folder, state, plan

    def claim(state, bid="A", evidence=None):
        args = ["claim", "--state", state, "--batch", bid]
        if evidence is not None:
            args += ["--evidence", evidence]
        code, obj, error = run(*args)
        assert code == 0, error
        return obj["attempt_id"]

    def receipt(folder, state, plan, aid, status="completed", iteration=0):
        artifact = folder / "A.txt"
        artifact.write_text("Synthetic fixture artifact; not evidence of real domain work.\n", encoding="utf-8")
        proof = folder / "inspection.txt"
        proof.write_text("Synthetic fixture checked for schema testing only.\n", encoding="utf-8")
        value = {
            "task_id": plan["task_id"], "batch_id": "A", "attempt_id": aid,
            "status": status, "summary": f"Synthetic outcome {status}, iteration {iteration}",
            "artifacts": [str(artifact)],
            "checks": [{"id": "C1", "result": "pass" if status == "completed" else "unknown", "evidence": str(proof)}],
            "side_effects": [], "next_action": "Inspect the actual evidence before following a dependent batch",
        }
        path = folder / f"receipt-{status}-{iteration}.json"
        write(path, value)
        assert run("finish", "--state", state, "--receipt", path)[0] == 0
        return path

    def brief(state):
        code, obj, error = run("show", "--state", state, "--brief")
        assert code == 0, error
        return obj

    def resolve(state, aid, outcome, reason):
        return run("resolve", "--state", state, "--attempt", aid, "--outcome", outcome, "--evidence", reason)

    f, s, p = case("S01_completed", dependent=True)
    a = claim(s)
    r = receipt(f, s, p, a)
    before = s.read_bytes()
    code, duplicate, error = run("finish", "--state", s, "--receipt", r)
    assert code == 0 and duplicate["idempotent"] and s.read_bytes() == before
    code, _, error = resolve(s, a, "awaiting-evidence", "Synthetic later review finds an error")
    assert code == 2 and s.read_bytes() == before
    view = brief(s)
    full = json.loads(s.read_text())
    assert "B" in view["next_eligible"] and "worker" not in full["batches"]["A"]["attempts"][0]
    observations.append({"id": "S01", "completed_reopen_error": json.loads(error),
                         "dependent_still_eligible": view["next_eligible"],
                         "completed_without_bind": True, "duplicate_is_idempotent": True})

    f, s, p = case("S02_unknown")
    a = claim(s)
    receipt(f, s, p, a, "uncertain")
    code, _, error = run("claim", "--state", s, "--batch", "B")
    assert code == 2
    blocker = json.loads(error)
    assert resolve(s, a, "blocked", "Synthetic adjudication only; this is not a real termination proof")[0] == 0
    b = claim(s, "B")
    observations.append({"id": "S02", "uncertain_blocks_independent": blocker,
                         "explicit_blocked_allows_independent": bool(b),
                         "warning": "Transition success does not prove that reconciliation is factually safe"})

    f, s, p = case("S03_not_started_budget", dependent=True)
    for i in range(3):
        a = claim(s, evidence=f"Synthetic new dispatch evidence {i}" if i else None)
        assert resolve(s, a, "not-started", f"Synthetic explicit dispatch rejection {i}")[0] == 0
    code, _, error = run("claim", "--state", s, "--batch", "A", "--evidence", "Fourth synthetic dispatch request")
    assert code == 2
    view = brief(s)
    assert view["next_eligible"] == [] and view["batches"][0]["status"] == "pending"
    observations.append({"id": "S03", "fourth_claim_error": json.loads(error), "brief": view})

    f, s, p = case("S04_recovery_view")
    a = claim(s)
    assert run("bind", "--state", s, "--attempt", a, "--worker", "synthetic-worker-identity")[0] == 0
    view = brief(s)
    full = json.loads(s.read_text())
    attempt = full["batches"]["A"]["attempts"][0]
    assert "worker" in attempt and "bound_at" in attempt
    assert "worker" not in view["batches"][0] and "updated_at" not in view and "budgets" not in view
    attempt["claimed_at"] = attempt["bound_at"] = "2000-01-01T00:00:00+00:00"
    write(f / "stale-state.json", full)
    stale = brief(f / "stale-state.json")
    assert stale["batches"][0]["status"] == "running" and stale["next_eligible"] == []
    receipt(f, s, p, a, "blocked")
    blocked_view = brief(s)
    full = json.loads(s.read_text())
    assert full["batches"]["A"]["attempts"][0]["receipts"][-1]["receipt"]["next_action"]
    observations.append({"id": "S04", "brief_running": view, "full_attempt_keys": sorted(attempt),
                         "stale_state_remains": stale["batches"][0]["status"],
                         "brief_blocked": blocked_view["batches"][0], "full_receipt_has_handoff": True})

    f, s, p = case("S05_same_attempt_repairs")
    a = claim(s)
    for i in range(4):
        if i:
            assert resolve(s, a, "awaiting-evidence", f"Synthetic new review evidence {i}")[0] == 0
        receipt(f, s, p, a, "needs_fix", i)
    full = json.loads(s.read_text())
    attempts = full["batches"]["A"]["attempts"]
    assert len(attempts) == 1 and len(attempts[0]["receipts"]) == 4
    observations.append({"id": "S05", "attempt_count": len(attempts), "needs_fix_receipts": len(attempts[0]["receipts"])})

    f, s, p = case("S06_plan_and_manual_edit")
    a = claim(s)
    receipt(f, s, p, a)
    code, _, error = run("init", "--state", s, "--plan", f / "plan.json")
    assert code == 2
    init_error = json.loads(error)
    code, _, help_text = run("amend", "--state", s)
    assert code == 2
    full = json.loads(s.read_text())
    full["plan"]["goal"] = "Another syntactically valid synthetic goal"
    full["plan"]["batches"][0]["criteria"][0]["text"] = "Changed text under the same criterion id"
    manual = f / "manual-valid-state.json"
    write(manual, full)
    assert run("show", "--state", manual)[0] == 0
    full["batches"]["A"]["attempts"][0]["receipts"][0]["receipt"]["summary"] = "Tampered receipt"
    damaged = f / "tampered-receipt-state.json"
    write(damaged, full)
    code, _, error = run("show", "--state", damaged)
    assert code == 2
    observations.append({"id": "S06", "existing_init_rejected": init_error,
                         "unsupported_amend": json.loads(help_text),
                         "valid_manual_goal_and_criterion_text_change_readable": True,
                         "receipt_digest_tamper_rejected": json.loads(error)})

    f, s, p = case("S07_lock")
    lock = s.with_name(s.name + ".lock")
    write(lock, {"fixture_only": True, "pid": 0, "created_at": "2000-01-01"})
    assert run("show", "--state", s)[0] == 0
    code, _, error = run("claim", "--state", s, "--batch", "A")
    assert code == 2
    assert not s.with_name(s.name + ".prev").exists()
    observations.append({"id": "S07", "lock_blocks_write": json.loads(error),
                         "show_works_with_lock": True, "previous_version_present": False})
    # Leave the known synthetic lock in place as evidence; no real lock is touched.

    write(out / "observations.json", observations)
    write(out / "run_metadata.json", {
        "python": platform.python_version(), "platform": platform.platform(),
        "snapshot_sha256": sha(SCRIPT), "probe_sha256": sha(Path(__file__)),
        "prediction_sha256": sha(BASE / "PREDICTIONS.md"),
        "cli_calls": len(calls), "cases": len(observations),
        "scope": "Synthetic local CLI behavior only; no actual host recovery or continuous execution",
    })
    print(json.dumps({"output": str(out), "cases": len(observations), "cli_calls": len(calls),
                      "note": "Observed old behavior; assertions are not an upgrade certification"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
