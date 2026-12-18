"""A no-input walkthrough using the real CLI and disposable fixture files."""
import io
import json
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from .ledger import Invalid

ENTRYPOINT = "settings-fixture"
RUN = "demo-check"
OLD = "build-41"
CURRENT = "build-42"
CRITERION = "settings-fixture reports auto-save enabled"


def run_demo(cli):
    print("Finishbench demo: real ledger, disposable settings fixture.")
    with TemporaryDirectory(prefix="finishbench-demo-") as tmp:
        workspace = Path(tmp)
        ledger = workspace / "walkthrough.json"

        def step(expected, *args, begins=None):
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = cli(["--ledger", str(ledger), *args])
            message = "\n".join(s for s in (out.getvalue().strip(), err.getvalue().strip()) if s)
            if code != expected or (begins is not None and not message.startswith(begins)):
                raise Invalid(f"Demo {args[0]} did not give the expected result (exit {code}): {message}")
            print(f"  exit {code}: {message}")

        def record(key, revision, origin, trace):
            step(0, "record", "--id", key, "--run", RUN, "--revision", revision,
                 "--entrypoint", ENTRYPOINT, "--origin", origin, "--outcome", "observed",
                 "--observer", "demo", "--trace", trace)

        def observe(key, revision):
            name = f"settings-{revision}.json"
            fixture = workspace / name
            fixture.write_text(json.dumps({"revision": revision, "auto_save": True}), encoding="utf-8")
            # The example really reads the settings artifact. Nothing external is run.
            observed = json.loads(fixture.read_text(encoding="utf-8"))
            if observed["revision"] != revision or observed["auto_save"] is not True:
                raise Invalid("Unexpected value in the demo fixture")
            print(f"  Observed auto-save enabled in {observed['revision']}.")
            record(key, revision, "actual", name)

        def verify(key, expected, begins):
            step(expected, "verify", "--evidence", key, "--run", RUN,
                 "--revision", CURRENT, "--entrypoint", ENTRYPOINT, begins=begins)

        step(0, "start", "--goal", "Check auto-save", "--scope", "Only this disposable fixture",
             "--accept", CRITERION, "--stop", "Never modify a real app")

        print("\n1. The older build passes, but that is not proof for the current build.")
        observe("old", OLD)
        verify("old", 1, "Not eligible: revision mismatch")

        print("\n2. A simulated pass for the current build is not an actual observation.")
        record("proxy", CURRENT, "synthetic", "simulated setting")
        verify("proxy", 1, "Not eligible: origin mismatch")

        print("\n3. Observe the current build and check the matching receipt.")
        observe("current", CURRENT)
        verify("current", 0, "Eligible: current")
    print("\nTemporary demo ledger and fixtures removed.")
