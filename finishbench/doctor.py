"""Read-only comparison of named installed skill files with this checkout."""
from pathlib import Path
import re

from .ledger import Invalid

CATALOG = Path(__file__).resolve().parent.parent / "skills"
MAX_BYTES = 256 * 1024
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*", re.ASCII)


def _read(root, name):
    path = root / name / "SKILL.md"
    try:
        resolved = path.resolve()
        if not resolved.is_relative_to(root):
            return "invalid", None
        if not resolved.exists():
            return "missing", None
        if not resolved.is_file():
            return "invalid", None
        with resolved.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            return "invalid", None
        return "read", raw.decode("utf-8").replace("\r\n", "\n")
    except (OSError, RuntimeError, UnicodeDecodeError):
        return "invalid", None


def inspect_skills(root, names):
    root = root.resolve()
    results = {}
    for name in names:
        if not NAME.fullmatch(name) or len(name) > 64:
            raise Invalid(f"Invalid skill name: {name!r}")
        state, expected = _read(CATALOG, name)
        if state != "read":
            raise Invalid(f"Unknown or unavailable checkout skill: {name}")
        state, installed = _read(root, name)
        results[name] = ("matching" if expected == installed else "different") if state == "read" else state
    return results
