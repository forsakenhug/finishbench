"""Black-box checks of the public CLI; inputs are disposable receipts."""
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WorkflowCLI(unittest.TestCase):
    def setUp(self):
        self.box = TemporaryDirectory()
        self.addCleanup(self.box.cleanup)
        self.ledger = Path(self.box.name) / "report.json"

    def cli(self, *args, ok=True):
        p = subprocess.run(
            [sys.executable, "-B", "-m", "finishbench", "--ledger", str(self.ledger), *args],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=15,
        )
        self.assertEqual(p.returncode == 0, ok, msg=f"{p.returncode}\n{p.stdout}\n{p.stderr}")
        return p

    def start(self, mode="direct"):
        self.cli("start", "--mode", mode, "--goal", "Check launch",
                 "--scope", "Disposable QA", "--accept", "Receipt reaches observer",
                 "--stop", "Do not run or deploy an application")

    def record(self, tag, *extra, origin="actual", outcome="observed",
               trace=None, run="r2", rev="build-2", entry="user-path", ok=True):
        return self.cli("record", "--id", tag, "--run", run, "--revision", rev,
                        "--entrypoint", entry, "--origin", origin, "--outcome", outcome,
                        "--observer", "observer-1", "--trace", trace or tag,
                        *extra, ok=ok)

    def verify(self, tag, *, outcome="observed", run="r2", rev="build-2",
               entry="user-path", ok=True):
        return self.cli("verify", "--evidence", tag, "--run", run, "--revision", rev,
                        "--entrypoint", entry, "--expect", outcome, ok=ok)

    def test_looks_green_but_wrong_run_or_workspace(self):
        self.start()
        self.record("old", run="r1", rev="build-1")
        original = self.ledger.read_bytes()
        self.verify("old", ok=False)
        self.verify("old", run="r1", ok=False)
        self.assertEqual(self.ledger.read_bytes(), original)
        self.record("new")
        self.verify("new", entry="different-user-path", ok=False)
        self.verify("new")

    def test_synthetic_receipt_cannot_certify_the_real_path(self):
        self.start()
        self.record("manual-probe", origin="synthetic")
        self.verify("manual-probe", ok=False)

    def test_silence_needs_matching_positive_control(self):
        self.start()
        self.record("not-calibrated", "--signal", "callback", outcome="absent")
        self.verify("not-calibrated", outcome="absent", ok=False)
        self.record("control", "--signal", "callback", "--calibration", "Known harmless stimulus")
        self.verify("control", ok=False)
        self.record("same-trace", "--signal", "callback", "--control", "control",
                    outcome="absent", trace="control")
        self.verify("same-trace", outcome="absent", ok=False)
        self.record("calibrated", "--signal", "callback", "--control", "control", outcome="absent")
        self.verify("calibrated", outcome="absent")

    def test_handoff_is_read_only_and_omits_trace_and_approval_reference(self):
        self.start("gated")
        self.cli("approve", "--target", "Disposable QA", "--reference", "private-approval-reference")
        self.cli("decision", "--id", "keep", "--text", "Keep current behavior")
        for i in range(6):
            self.record(f"record-{i}", origin="synthetic", trace=f"private-trace-{i}")
        before = self.ledger.read_bytes()
        result = self.cli("handoff")
        handoff = json.loads(result.stdout)
        self.assertEqual(handoff["format"], "finishbench-handoff-1")
        self.assertEqual(handoff["contract"]["stop"], "Do not run or deploy an application")
        self.assertEqual(handoff["decisions"][0]["id"], "keep")
        self.assertEqual([e["id"] for e in handoff["observations"]], [f"record-{i}" for i in range(1, 6)])
        self.assertEqual(handoff["observations"][-1]["origin"], "synthetic")
        self.assertIn("not verified evidence or permission", handoff["warning"])
        self.assertNotIn("private-trace", result.stdout)
        self.assertNotIn("private-approval-reference", result.stdout)
        self.assertEqual(self.ledger.read_bytes(), before)

    def test_recorded_scope_and_decision_survive_separate_invocations(self):
        self.start("bounded")
        self.cli("decision", "--id", "expiry", "--text", "Links do expire")
        self.cli("decision", "--id", "duration", "--parent", "expiry", "--text", "Default 24h")
        self.cli("resume")
        ledger = json.loads(self.ledger.read_text(encoding="utf-8"))
        self.assertEqual([x["id"] for x in ledger["decisions"]], ["expiry", "duration"])
        self.assertEqual(ledger["decisions"][1]["parent"], "expiry")
        self.assertEqual(ledger["contract"]["scope"], "Disposable QA")


if __name__ == "__main__":
    unittest.main()
