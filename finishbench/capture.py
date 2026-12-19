"""Capture one explicitly invoked test command, then check its checkout identity."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys

SCHEMA = "finishbench-local-run-1"
GIT_OVERRIDES = {
    "GIT_DIR", "GIT_COMMON_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX",
    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
}
OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")


class Refused(Exception):
    pass


def git_env():
    return {k: v for k, v in os.environ.items() if k.upper() not in GIT_OVERRIDES}


def git(cwd, *args):
    try:
        run = subprocess.run(["git", "-C", str(cwd), *args], env=git_env(),
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, timeout=30)
    except subprocess.TimeoutExpired as exc:
        raise Refused("Git inspection timed out") from exc
    if run.returncode:
        raise Refused("Could not inspect the requested Git checkout")
    return run.stdout


def target(path, relative):
    root = path.resolve(strict=True)
    rel = Path(relative)
    if rel.is_absolute() or rel.anchor or ".." in rel.parts:
        raise Refused("Project entrypoint must be inside the checkout")
    cwd = (root / rel).resolve(strict=True)
    if not cwd.is_dir() or not cwd.is_relative_to(root):
        raise Refused("Project entrypoint must be a directory inside the checkout")
    for directory in (root, cwd):
        actual = Path(os.fsdecode(git(directory, "rev-parse", "--show-toplevel").rstrip(b"\r\n"))).resolve()
        if actual != root:
            raise Refused("This target is not the exact Git worktree root and project entrypoint")
    return root, cwd


def clean_revision(root):
    revision = git(root, "rev-parse", "--verify", "HEAD^{commit}").decode("ascii").strip()
    if not OID.fullmatch(revision):
        raise Refused("Could not identify the checkout commit")
    if git(root, "--no-optional-locks", "status", "--porcelain=v1", "-z", "--untracked-files=all",
           "--ignore-submodules=none"):
        raise Refused("Checkout has staged, modified or untracked files; use a clean test worktree")
    return revision


def capture(root, cwd, expect, command, timeout):
    if clean_revision(root) != expect:
        raise Refused("Wrong checkout revision; the command was not started")
    started = datetime.now(timezone.utc).isoformat()
    try:
        child = subprocess.run(command, cwd=cwd, env=git_env(), shell=False, stdin=subprocess.DEVNULL,
                               stdout=sys.stderr, stderr=sys.stderr, timeout=timeout, check=False)
    except subprocess.TimeoutExpired as exc:
        raise Refused("Command timed out; no passing receipt exists") from exc
    if clean_revision(root) != expect:
        raise Refused("Checkout changed during the command; no passing receipt exists")
    result = {
        "schema": SCHEMA, "repository_root": str(root), "entrypoint": cwd.relative_to(root).as_posix(),
        "head": expect, "argv": command, "started_utc": started,
        "finished_utc": datetime.now(timezone.utc).isoformat(), "exit_code": child.returncode,
    }
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if child.returncode == 0 else 1


def verify(root, cwd, expect, receipt):
    with receipt.open("rb") as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise Refused("Receipt exceeds 64 KiB")
    record = json.loads(raw)
    if not isinstance(record, dict) or record.get("schema") != SCHEMA:
        raise Refused("Not a local run receipt")
    if record.get("repository_root") != str(root) or record.get("entrypoint") != cwd.relative_to(root).as_posix():
        raise Refused("Different worktree or project entrypoint")
    if record.get("head") != expect or clean_revision(root) != expect:
        raise Refused("Stale receipt: the run and clean checkout do not match the expected revision")
    code = record.get("exit_code")
    if type(code) is not int or code != 0:
        raise Refused("Recorded process did not exit successfully")
    argv = record.get("argv")
    if not isinstance(argv, list) or not argv or not all(isinstance(x, str) for x in argv):
        raise Refused("Receipt has no valid command description")
    print("Matches this checkout. This is a local receipt for the named process, not full coverage or an attestation.")
    return 0


def main(argv=None):
    values = list(sys.argv[1:] if argv is None else argv)
    index = values.index("--") if "--" in values else len(values)
    command = values[index+1:]
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    run = sub.add_parser("run", help="invoke one trusted local test executable after --")
    check = sub.add_parser("verify", help="compare a receipt with the current clean checkout")
    for item in (run, check):
        item.add_argument("--repo", type=Path, required=True)
        item.add_argument("--project", default=".", help="project directory relative to the worktree root")
        item.add_argument("--head", required=True, help="full lowercase commit ID")
    run.add_argument("--timeout", type=int, default=120)
    check.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args(values[:index])
    if (args.mode == "run" and (not command or not 1 <= args.timeout <= 3600)) or (
            args.mode == "verify" and index != len(values)):
        parser.error("run requires -- and a command (timeout 1-3600 seconds); verify does not take a command")
    if not OID.fullmatch(args.head):
        parser.error("--head must be a full lowercase Git commit ID")
    try:
        root, cwd = target(args.repo, args.project)
        if args.mode == "run":
            return capture(root, cwd, args.head, command, args.timeout)
        return verify(root, cwd, args.head, args.receipt)
    except (Refused, OSError, ValueError) as exc:
        print("Not accepted: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
