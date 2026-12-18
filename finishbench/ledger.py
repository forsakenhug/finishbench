"""File format, atomic storage and eligibility rules for a Finishbench ledger.

Values are local, self-reported observations, not signed attestations. The
caller, not this module, supplies the current run, artifact and entry point.
"""
import json
import os
import re
import stat
import tempfile
from contextlib import contextmanager
from pathlib import Path

VERSION = 1
MAX_BYTES = 2 * 1024 * 1024
MODES = ("direct", "bounded", "gated")
ORIGINS = ("actual", "synthetic")
OUTCOMES = ("observed", "absent", "failed")
CONTRACT_FIELDS = {"goal", "scope", "accept", "stop", "mode"}
EVENT_FIELDS = {"id", "run", "revision", "entrypoint", "origin", "outcome",
                "observer", "trace", "signal", "calibration", "control", "criterion"}


class Invalid(ValueError):
    """Malformed input, damaged ledger, or invalid state transition."""


class Refused(Exception):
    """Well-formed evidence does not support the claim being made."""


def check(condition, message):
    if not condition:
        raise Invalid(message)


def shape(obj, keys, label):
    check(type(obj) is dict and set(obj) == keys, "Invalid fields in " + label)


def text(value, name):
    check(type(value) is str and 0 < len(value) <= 2048
          and value == value.strip() and value.isprintable(),
          name + " must be nonempty printable text (max 2048; no outside spaces)")
    return value


def identifier(value, label):
    check(type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", value),
          label + " must be a 1-64 character ID: letters, digits, dot, underscore or dash")
    return value


def choice(value, options, name):
    check(value in options, name + " must be one of: " + ", ".join(options))


def new(contract):
    return validate({"version": VERSION, "contract": contract, "approval": None,
                     "decisions": [], "evidence": []})


def validate(data):
    shape(data, {"version", "contract", "approval", "decisions", "evidence"}, "ledger")
    check(type(data["version"]) is int and data["version"] == VERSION, "Unsupported ledger version")
    c = data["contract"]
    shape(c, CONTRACT_FIELDS, "contract")
    for k in ("goal", "scope", "accept", "stop"):
        text(c[k], k)
    choice(c["mode"], MODES, "mode")
    app = data["approval"]
    if app is not None:
        shape(app, {"target", "reference"}, "approval")
        text(app["reference"], "approval reference")
        check(c["mode"] == "gated" and app["target"] == c["scope"],
              "Approval must target the exact scope of a gated contract")
    decisions, evidence = data["decisions"], data["evidence"]
    check(type(decisions) is list and type(evidence) is list, "Entries must be lists")
    known = set()
    for d in decisions:
        shape(d, {"id", "parent", "text"}, "decision")
        key = identifier(d["id"], "decision id")
        text(d["text"], "decision text")
        check(key not in known, "Duplicate decision ID: " + key)
        if d["parent"] is not None:
            parent = identifier(d["parent"], "parent")
            check(parent in known, "Parent decision must already exist: " + parent)
        known.add(key)
    check(not evidence or c["mode"] != "gated" or app is not None,
          "Gated contract needs a recorded approval before evidence")
    prior = set()
    for e in evidence:
        shape(e, EVENT_FIELDS, "evidence")
        key = identifier(e["id"], "evidence id")
        check(key not in prior, "Duplicate evidence ID: " + key)
        for k in ("run", "revision", "entrypoint", "observer", "trace"):
            text(e[k], k)
        check(e["criterion"] == c["accept"], "Evidence criterion differs from the contract")
        choice(e["origin"], ORIGINS, "origin")
        choice(e["outcome"], OUTCOMES, "outcome")
        for k in ("calibration", "signal"):
            if e[k] is not None:
                text(e[k], k)
        if e["calibration"] is not None:
            check(e["outcome"] == "observed" and e["signal"] is not None and e["control"] is None,
                  "A calibration needs an observed signal and cannot cite a control")
        if e["outcome"] == "absent":
            check(e["signal"] is not None, "An absence observation must name a signal")
        if e["control"] is not None:
            control = identifier(e["control"], "control")
            check(e["outcome"] == "absent" and control in prior,
                  "Control must cite an earlier record and is for absence observations only")
        prior.add(key)
    return data


def no_duplicates(pairs):
    result = {}
    for k, v in pairs:
        check(k not in result, "Duplicate JSON field in ledger")
        result[k] = v
    return result


def regular(path):
    check(stat.S_ISREG(path.lstat().st_mode), "Ledger must be a regular file, not a link or device")


def read(path):
    regular(path)
    with path.open("rb") as f:
        raw = f.read(MAX_BYTES + 1)
    check(len(raw) <= MAX_BYTES, "Ledger exceeds the 2 MiB size limit")
    try:
        return validate(json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicates))
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise Invalid("Invalid UTF-8 JSON ledger") from exc


def write(path, data):
    validate(data)
    raw = (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")
    check(len(raw) <= MAX_BYTES, "Change would exceed the 2 MiB ledger limit")
    name = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix="." + path.name + ".",
                                         suffix=".tmp", delete=False) as temp:
            name = temp.name
            temp.write(raw)
            temp.flush()
            os.fsync(temp.fileno())
        os.replace(name, path)
        name = None
    finally:
        if name is not None:
            Path(name).unlink(missing_ok=True)


@contextmanager
def mutation(path):
    # Cooperating writers use a per-ledger lock. Readers see old or new JSON.
    # If the process is killed, a leftover lock requires operator inspection.
    lock = path.with_name("." + path.name + ".finishbench.lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise Invalid("Ledger is locked; if an earlier process died, inspect the lock before retrying") from exc
    try:
        os.close(fd)
        yield
    finally:
        lock.unlink(missing_ok=True)


def checked_path(raw):
    """Do not resolve symlinks to the leaf or silently create missing parents."""
    path = Path(raw)
    check(bool(path.name) and path.name not in {".", ".."}, "Choose a ledger filename")
    return path


def eligible(data, evidence_id, run, revision, entrypoint, expected):
    validate(data)
    identifier(evidence_id, "evidence id")
    for k, v in (("run", run), ("revision", revision), ("entrypoint", entrypoint)):
        text(v, k)
    choice(expected, ("observed", "absent"), "expected outcome")
    if data["contract"]["mode"] == "bounded" and not data["decisions"]:
        raise Refused("bounded scope requires a decision with a reason")
    events = {e["id"]: e for e in data["evidence"]}
    e = events.get(evidence_id)
    if e is None:
        raise Refused("no such evidence ID")
    for field, wanted in (("run", run), ("revision", revision), ("entrypoint", entrypoint),
                          ("origin", "actual"), ("outcome", expected)):
        if e[field] != wanted:
            raise Refused(field + " mismatch: recorded " + e[field] + ", required " + wanted)
    if e["calibration"] is not None:
        raise Refused("a positive-control record is not evidence for the actual claim")
    after = False
    for later in data["evidence"]:
        if later["id"] == evidence_id:
            after = True
            continue
        if (after and later["origin"] == "actual" and later["calibration"] is None
                and later["outcome"] != expected
                and all(later[field] == e[field] for field in ("run", "revision", "entrypoint", "criterion"))
                and (not later["signal"] or not e["signal"] or later["signal"] == e["signal"])):
            raise Refused("later actual record " + later["id"] + " contradicts this result; reconcile before claiming it")
    if expected == "absent":
        ctrl = events.get(e["control"])
        if ctrl is None or ctrl["calibration"] is None or ctrl["outcome"] != "observed":
            raise Refused("absence requires an explicitly recorded observed positive control")
        for field in ("run", "revision", "entrypoint", "observer", "signal", "origin"):
            if ctrl[field] != e[field]:
                raise Refused("positive control does not match the observation's " + field)
        if ctrl["trace"] == e["trace"]:
            raise Refused("control and absence need distinct trace references (or distinct anchored locations)")
    return e
