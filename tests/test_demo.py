"""The onboarding command exercises the real ledger without editing a checkout."""
import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from finishbench.__main__ import main


ROOT = Path(__file__).resolve().parents[1]
CONTEXT = ["--run", "run", "--revision", "rev", "--entrypoint", "fixture"]


class DemoTests(unittest.TestCase):
    def invoke(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            try:
                code = main(list(args))
            except SystemExit as exc:  # argparse usage errors
                code = exc.code
        return code, out.getvalue(), err.getvalue()

    def test_real_module_demo_is_noninteractive_and_has_no_persistent_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            work, scratch = base / "work", base / "scratch"
            work.mkdir()
            scratch.mkdir()
            sentinel = work / "walkthrough.json"
            sentinel.write_bytes(b"do not touch\n")
            env = {**os.environ, "PYTHONPATH": str(ROOT), "PYTHONDONTWRITEBYTECODE": "1",
                   "TMPDIR": str(scratch), "TEMP": str(scratch), "TMP": str(scratch)}
            result = subprocess.run([sys.executable, "-m", "finishbench", "demo"], cwd=work, env=env,
                                    stdin=subprocess.DEVNULL, capture_output=True, text=True,
                                    encoding="utf-8", timeout=15)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual("", result.stderr)
            for snippet in ("exit 1: Not eligible: revision mismatch",
                            "exit 1: Not eligible: origin mismatch", "exit 0: Eligible: current",
                            "Self-reported evidence only.", "Temporary demo ledger and fixtures removed."):
                self.assertIn(snippet, result.stdout)
            self.assertNotIn(str(base), result.stdout)
            self.assertEqual(b"do not touch\n", sentinel.read_bytes())
            self.assertEqual([sentinel], list(work.iterdir()))
            self.assertEqual([], list(scratch.iterdir()))

    def test_unexpected_acceptance_is_reported_and_temp_files_are_removed(self):
        with tempfile.TemporaryDirectory() as tmp:
            def inside_scratch(**kwargs):
                return tempfile.TemporaryDirectory(dir=tmp, **kwargs)

            with patch("finishbench._demo.TemporaryDirectory", side_effect=inside_scratch):
                with patch("finishbench.ledger.eligible", return_value={"id": "old", "criterion": "anything"}):
                    code, out, err = self.invoke("demo")
            self.assertEqual(2, code)
            self.assertIn("Demo verify did not give the expected result (exit 0)", err)
            self.assertNotIn("Temporary demo ledger and fixtures removed.", out)
            self.assertEqual([], list(Path(tmp).iterdir()))

    def test_demo_does_not_accept_a_ledger_argument(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "example.json"
            ledger.write_bytes(b"do not touch\n")
            for args in (("--ledger", str(ledger), "demo"), ("demo", "--ledger", str(ledger))):
                with self.subTest(args=args):
                    code, _, err = self.invoke(*args)
                    self.assertEqual(2, code)
                    self.assertIn("--ledger", err)
                    self.assertEqual(b"do not touch\n", ledger.read_bytes())

    def test_every_ordinary_command_still_requires_a_ledger(self):
        commands = [
            ["start", "--goal", "a", "--scope", "b", "--accept", "c", "--stop", "d"],
            ["status"],
            ["resume"],
            ["decision", "--id", "decision", "--text", "some text"],
            ["approve", "--target", "b", "--reference", "ref"],
            ["record", "--id", "sample", "--origin", "synthetic", "--outcome", "observed",
             "--observer", "example", "--trace", "example", *CONTEXT],
            ["verify", "--evidence", "sample", *CONTEXT],
        ]
        for args in commands:
            with self.subTest(cmd=args[0]):
                code, _, err = self.invoke(*args)
                self.assertEqual(2, code)
                self.assertIn("--ledger PATH is required", err)

    def test_verify_refusal_remains_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "data.json"
            prefix = ["--ledger", str(ledger)]
            self.assertEqual(0, self.invoke(*prefix, "start", "--goal", "a", "--scope", "b",
                                          "--accept", "c", "--stop", "d")[0])
            self.assertEqual(0, self.invoke(*prefix, "record", "--id", "sample", "--origin", "synthetic",
                                          "--outcome", "observed", "--observer", "example", "--trace", "example",
                                          *CONTEXT)[0])
            initial = ledger.read_bytes()
            code, _, err = self.invoke(*prefix, "verify", "--evidence", "sample", *CONTEXT)
            self.assertEqual(1, code)
            self.assertIn("origin mismatch", err)
            self.assertEqual(initial, ledger.read_bytes())
            self.assertEqual([ledger], list(Path(tmp).iterdir()))

    def test_help_lists_demo_and_describes_ledger_requirement(self):
        code, out, _ = self.invoke("--help")
        self.assertEqual(0, code)
        self.assertIn("demo", out)
        self.assertIn("required except for demo", out)
