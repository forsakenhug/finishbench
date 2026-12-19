"""Finishbench CLI: run demo, or use --ledger PATH COMMAND for real work."""
import argparse
import json
import os
import sys
from pathlib import Path

from . import ledger as L


def parser():
    p = argparse.ArgumentParser(
        prog="python -m finishbench",
        description="Keep an explicit task contract and check the eligibility of self-reported evidence.",
        epilog="Exit 0: applied/eligible. Exit 1: claim not supported. Exit 2: invalid state, arguments or I/O.")
    p.add_argument("--ledger", metavar="PATH", help="local JSON file; required except for demo and doctor")
    commands = p.add_subparsers(dest="cmd", required=True)

    commands.add_parser(
        "demo", help="try a disposable walkthrough without any setup",
        description="See stale and simulated evidence refused, then a matching observation accepted. "
                    "Uses temporary files only and does not take a ledger argument.")
    doctor = commands.add_parser("doctor", help="compare Skill files at one explicit install root")
    doctor.add_argument("--skills-root", type=Path, required=True)
    doctor.add_argument("--skill", action="append", required=True, help="repeat for each skill to check")
    start = commands.add_parser("start", help="create one contract; never overwrite an existing ledger")
    start.add_argument("--goal", required=True, help="one change or decision to deliver")
    start.add_argument("--scope", required=True, help="allowed target and action, not a blanket permission")
    start.add_argument("--accept", required=True, help="one observable acceptance criterion")
    start.add_argument("--stop", required=True, help="when to pause or hand over")
    start.add_argument("--mode", choices=L.MODES, default="direct",
                       help="direct for a small change, bounded for a tracked decision, gated for explicit approval")
    commands.add_parser("status", help="describe the contract and recorded evidence; does not re-run anything")
    commands.add_parser("resume", help="recover recent decisions, evidence IDs, and the next step")
    commands.add_parser("handoff", help="export a compact read-only continuation brief")
    decision = commands.add_parser("decision", help="append an immutable decision, optionally replying to an earlier one")
    decision.add_argument("--id", required=True)
    decision.add_argument("--text", required=True, help="decision and reason")
    decision.add_argument("--parent", help="existing decision ID")
    app = commands.add_parser("approve", help="record reported permission for this exact gated scope")
    app.add_argument("--target", required=True, help="must exactly equal the contract scope")
    app.add_argument("--reference", required=True, help="where permission for the operation was given; not credentials")
    rec = commands.add_parser("record", help="append an observation, including a failure or synthetic run")
    rec.add_argument("--id", required=True)
    rec.add_argument("--run", required=True, help="identity of this run, not a command to run")
    rec.add_argument("--revision", required=True, help="artifact revision/build identifier")
    rec.add_argument("--entrypoint", required=True, help="path or surface actually exercised")
    rec.add_argument("--origin", required=True, choices=L.ORIGINS,
                     help="actual: actual surface observed; synthetic: proxy, mock, or inference")
    rec.add_argument("--outcome", required=True, choices=L.OUTCOMES)
    rec.add_argument("--observer", required=True, help="which instrument/person observed the result")
    rec.add_argument("--trace", required=True, help="reference to the source of the observation, never opened or executed")
    rec.add_argument("--signal", help="signal being observed; required for absence and calibration")
    rec.add_argument("--calibration", metavar="STIMULUS", help="make this a positive control; name the known stimulus")
    rec.add_argument("--control", metavar="ID", help="earlier positive-control evidence ID")
    verify = commands.add_parser("verify", help="test eligibility for a specific actual claim; read-only")
    verify.add_argument("--evidence", required=True, metavar="ID")
    verify.add_argument("--revision", required=True, help="expected artifact revision")
    verify.add_argument("--entrypoint", required=True, help="expected real user-facing path or surface")
    verify.add_argument("--run", required=True, help="expected run identity")
    verify.add_argument("--expect", choices=("observed", "absent"), default="observed")
    return p


def summary(data, resume):
    c = data["contract"]
    print("Goal: " + c["goal"])
    print("Mode: " + c["mode"] + " | Scope: " + c["scope"])
    print("Accept: " + c["accept"])
    print("Stop: " + c["stop"])
    app = data["approval"]
    if c["mode"] == "gated":
        print("Approval: " + (app["reference"] + " (reported for " + app["target"] + ")" if app else "missing"))
    decisions, evidence = data["decisions"], data["evidence"]
    print(f"Decisions: {len(decisions)} | Evidence records: {len(evidence)} (self-reported)")
    if not resume:
        return
    for d in decisions[-3:]:
        parent = (" <- " + d["parent"]) if d["parent"] else ""
        print("Decision " + d["id"] + parent + ": " + d["text"])
    for e in evidence[-3:]:
        print(f"Evidence {e['id']}: {e['origin']} / {e['outcome']} | {e['run']} @ {e['revision']} | {e['entrypoint']}")
    if c["mode"] == "gated" and not app:
        print("Next: stop at the gate; obtain approval for this scope before recording evidence.")
    elif c["mode"] == "bounded" and not decisions:
        print("Next: record a decision and its reason before relying on evidence for this bounded change.")
    elif not evidence:
        print("Next: observe the acceptance criterion through its actual entry point, then record evidence.")
    else:
        print("Next: verify the relevant evidence ID against the run, revision, and entry point you intend to claim.")


def dispatch(a):
    path = L.checked_path(a.ledger)
    if a.cmd in ("status", "resume"):
        summary(L.read(path), a.cmd == "resume")
        return
    if a.cmd == "handoff":
        data = L.read(path)
        print(json.dumps({
            "format": "finishbench-handoff-1",
            "warning": "Self-reported history, not verified evidence or permission. Review before sharing.",
            "contract": data["contract"],
            "decisions": data["decisions"][-3:],
            "observations": [
                {k: e[k] for k in ("id", "run", "revision", "entrypoint", "origin", "outcome")}
                for e in data["evidence"][-5:]
            ],
            "next": "Confirm current workspace and revision; verify the intended receipt locally before relying on it.",
        }, ensure_ascii=True, indent=2))
        return
    if a.cmd == "verify":
        data = L.read(path)
        e = L.eligible(data, a.evidence, a.run, a.revision, a.entrypoint, a.expect)
        print(f"Eligible: {e['id']} for criterion: {e['criterion']}")
        print("Self-reported evidence only. No trace opened, command executed, or result independently confirmed.")
        return
    with L.mutation(path):
        if a.cmd == "start":
            L.check(not os.path.lexists(path), "Ledger already exists; start never overwrites it")
            data = L.new({k: getattr(a, k) for k in L.CONTRACT_FIELDS})
            notice = "Started " + a.mode + " contract."
        else:
            data = L.read(path)
            if a.cmd == "decision":
                data["decisions"].append({"id": a.id, "parent": a.parent, "text": a.text})
                notice = "Decision recorded: " + a.id
            elif a.cmd == "approve":
                L.check(data["approval"] is None, "Approval already recorded; create a new contract for new scope")
                data["approval"] = {"target": a.target, "reference": a.reference}
                notice = "Reported approval recorded for the exact contract scope; it is not an identity check."
            else:
                rec = {k: getattr(a, k) for k in L.EVENT_FIELDS if k != "criterion"}
                rec["criterion"] = data["contract"]["accept"]
                data["evidence"].append(rec)
                notice = "Observation recorded: " + a.id + " (not yet verified)"
        L.write(path, data)
    print(notice)


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    if args.cmd in ("demo", "doctor"):
        if args.ledger is not None:
            p.error(args.cmd + " does not accept --ledger")
    elif args.ledger is None:
        p.error("--ledger PATH is required for " + args.cmd)
    try:
        if args.cmd == "demo":
            from ._demo import run_demo
            run_demo(main)
        elif args.cmd == "doctor":
            from .doctor import inspect_skills
            results = inspect_skills(args.skills_root, args.skill)
            for name, result in results.items():
                print(f"{name}: {result}")
            print("File check only; client discovery and activation not tested.")
            return 0 if all(result == "matching" for result in results.values()) else 1
        else:
            dispatch(args)
    except L.Refused as exc:
        print("Not eligible: " + str(exc), file=sys.stderr)
        return 1
    except (L.Invalid, OSError) as exc:
        print("Finishbench: " + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
