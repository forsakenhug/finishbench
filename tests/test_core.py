"""End-to-end ledger rules, using only disposable paths and benign observations."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from finishbench import ledger as L
from finishbench.__main__ import main


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "contract.json"

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            try:
                code = main(["--ledger", str(self.path), *args])
            except SystemExit as exc:  # argparse parse-time errors
                code = exc.code
        return code, out.getvalue() + err.getvalue()

    def code(self, expected, *args):
        code, msg = self.cli(*args)
        self.assertEqual(expected, code, msg)
        return msg

    def start(self, mode="direct"):
        return self.code(0, "start", "--mode", mode, "--goal", "Restore the color",
                         "--scope", "edit palette", "--accept", "badge has a blue edge",
                         "--stop", "stop at a data migration")

    def record(self, key, expect_code=0, **kwargs):
        fields = {"id": key, "run": "run-1", "revision": "rev-3", "entrypoint": "settings",
                  "origin": "actual", "outcome": "observed", "observer": "browser",
                  "trace": "capture#" + key}
        fields.update(kwargs)
        args = [token for k, v in fields.items() for token in ("--" + k, v)]
        return self.code(expect_code, "record", *args)

    def verify(self, key, code=0, **kwargs):
        fields = {"evidence": key, "run": "run-1", "revision": "rev-3", "entrypoint": "settings"}
        fields.update(kwargs)
        return self.code(code, "verify", *(x for k, v in fields.items() for x in ("--" + k, v)))

    def test_start_requires_explicit_contract_and_never_overwrites(self):
        self.code(2, "start", "--goal", "a", "--scope", "b", "--accept", "c")
        self.assertFalse(self.path.exists())
        self.start()
        before = self.path.read_bytes()
        self.code(2, "start", "--goal", "e", "--scope", "b", "--accept", "c", "--stop", "d")
        self.assertEqual(before, self.path.read_bytes())

    def test_status_resume_do_not_mutate_ledger(self):
        self.start()
        self.code(0, "decision", "--id", "d1", "--text", "Only change existing palette")
        self.code(0, "decision", "--id", "d2", "--parent", "d1", "--text", "Keep contrast")
        self.record("e1")
        before = self.path.read_bytes()
        self.assertIn("Evidence records: 1", self.code(0, "status"))
        resume = self.code(0, "resume")
        for token in ("d2 <- d1", "rev-3", "Evidence e1", "stop at a data migration"):
            self.assertIn(token, resume)
        self.assertEqual(before, self.path.read_bytes())

    def test_decisions_are_unique_and_require_an_earlier_parent(self):
        self.start()
        self.code(2, "decision", "--id", "d1", "--text", "Missing", "--parent", "d2")
        self.code(0, "decision", "--id", "d1", "--text", "Initial")
        self.code(2, "decision", "--id", "d1", "--text", "Overwrite")
        self.assertEqual(1, len(L.read(self.path)["decisions"]))

    def test_gated_contract_requires_exact_approval_target(self):
        self.start("gated")
        self.record("e1", 2)
        self.code(2, "approve", "--target", "different", "--reference", "review#1")
        self.code(0, "approve", "--target", "edit palette", "--reference", "review#4")
        self.code(2, "approve", "--target", "edit palette", "--reference", "replace it")
        self.record("e1")
        self.assertIn("Self-reported", self.verify("e1"))

    def test_direct_mode_needs_no_decision_bounded_mode_does(self):
        self.start("bounded")
        self.record("e")
        self.assertIn("decision", self.verify("e", 1))
        self.code(0, "decision", "--id", "d", "--text", "Use existing renderer because it has the correct scope")
        self.verify("e")

    def test_proxy_evidence_fails_even_if_outcome_and_target_match(self):
        self.start()
        self.record("mock", origin="synthetic")
        self.assertIn("origin mismatch", self.verify("mock", 1))
        self.record("real")
        self.verify("real")
        self.assertIn("no such evidence ID", self.verify("missing", 1))

    def test_wrong_revision_entrypoint_or_run_refused(self):
        self.start()
        self.record("e")
        for field, bad in (("revision", "rev-6"), ("entrypoint", "admin"), ("run", "other")):
            with self.subTest(field=field):
                self.assertIn(field + " mismatch", self.verify("e", 1, **{field: bad}))
        self.verify("e")

    def test_failed_observations_are_retained_but_do_not_close_claim(self):
        self.start()
        self.record("failed", outcome="failed")
        self.assertIn("outcome mismatch", self.verify("failed", 1))
        self.assertEqual("failed", L.read(self.path)["evidence"][0]["outcome"])

    def test_later_contradiction_blocks_cherry_picking_old_record(self):
        self.start()
        self.record("early")
        self.record("later", outcome="failed")
        self.assertIn("later", self.verify("early", 1))
        self.record("afterfix", revision="rev-4")
        self.verify("afterfix", revision="rev-4")

    def test_synthetic_or_unrelated_failure_does_not_supersede_actual_result(self):
        self.start()
        self.record("good")
        self.record("proxy", outcome="failed", origin="synthetic")
        self.record("other", outcome="failed", run="run-2")
        self.verify("good")

    def test_unknown_control_and_blank_trace_rejected_without_overwrite(self):
        self.start()
        before = self.path.read_bytes()
        self.record("blank", 2, trace=" ")
        self.record("orphan", 2, outcome="absent", control="unknown", signal="blue-edge")
        self.record("notcal", 2, outcome="observed", calibration="stimulus")
        self.record("blank-signal", 2, outcome="absent")
        self.assertEqual(before, self.path.read_bytes())

    def test_absence_without_positive_control_or_using_ordinary_result_fails(self):
        self.start()
        self.record("missing", outcome="absent", signal="blue-edge")
        self.assertIn("positive control", self.verify("missing", 1, expect="absent"))
        self.record("ordinary")
        self.record("unrelated", outcome="absent", signal="blue-edge", control="ordinary")
        self.assertIn("positive control", self.verify("unrelated", 1, expect="absent"))

    def test_absence_control_requires_same_context_signal_and_independent_trace_reference(self):
        self.start()
        self.record("ctrl", signal="blue-edge", calibration="known visible blue badge")
        for i, (field, wrong) in enumerate((("run", "run-2"), ("revision", "rev-4"), ("entrypoint", "other"),
                                             ("observer", "screenshot"), ("signal", "red-edge"),
                                             ("trace", "capture#ctrl"))):
            with self.subTest(field=field):
                key = "e" + str(i)
                args = {"outcome": "absent", "signal": "blue-edge", "control": "ctrl", field: wrong}
                self.record(key, **args)
                target = {field: wrong} if field in ("run", "revision", "entrypoint") else {}
                self.assertIn("control", self.verify(key, 1, expect="absent", **target).lower())

    def test_synthetic_positive_control_is_not_actual_calibration(self):
        self.start()
        self.record("ctrl", origin="synthetic", signal="blue-edge", calibration="badge fixture")
        self.record("target", outcome="absent", signal="blue-edge", control="ctrl")
        self.assertIn("origin", self.verify("target", 1, expect="absent"))

    def test_calibrated_absence_passes_but_control_itself_is_not_claim_evidence(self):
        self.start()
        self.record("c", signal="blue-edge", calibration="known visible blue badge")
        self.assertIn("control record", self.verify("c", 1))
        self.record("a", outcome="absent", signal="blue-edge", control="c")
        self.verify("a", expect="absent")

    def test_duplicate_evidence_and_nonprinting_text_rejected(self):
        self.start()
        self.record("e")
        before = self.path.read_bytes()
        self.record("e", 2)
        self.record("bad", 2, observer="output\ninjection")
        self.assertEqual(before, self.path.read_bytes())

    def test_malformed_json_unknown_version_shape_and_inconsistent_claim_fail_closed(self):
        self.start()
        self.record("e")
        original = json.loads(self.path.read_text("utf-8"))
        malformed = ["{", '{"version":1,"version":1}', "[]"]
        for bad in (True, 2):
            item = dict(original, version=bad)
            malformed.append(json.dumps(item))
        fraudulent = json.loads(json.dumps(original))
        fraudulent["evidence"][0]["criterion"] = "a different criterion"
        malformed.append(json.dumps(fraudulent))
        malformed.append(json.dumps(dict(original, unexpected=True)))
        for value in malformed:
            with self.subTest(value=value[:36]):
                self.path.write_text(value, encoding="utf-8")
                self.code(2, "status")
                before = self.path.read_bytes()
                self.code(2, "decision", "--id", "x", "--text", "try")
                self.assertEqual(before, self.path.read_bytes())

    def test_injected_filesystem_failure_leaves_prior_json_and_no_temp_or_lock(self):
        self.start()
        before = self.path.read_bytes()
        with patch("finishbench.ledger.os.replace", side_effect=OSError("simulated disk error")):
            self.record("e", 2)
        self.assertEqual(before, self.path.read_bytes())
        self.assertEqual([self.path], list(self.path.parent.iterdir()))

    def test_overlapping_writer_cannot_enter_without_losing_old_data(self):
        self.start()
        before = self.path.read_bytes()
        with L.mutation(self.path):
            self.assertIn("locked", self.record("e", 2))
            self.code(0, "status")  # readers can inspect the atomic snapshot
        self.assertEqual(before, self.path.read_bytes())

    def test_trace_reference_is_never_opened_or_executed(self):
        self.start()
        missing = self.path.parent / "trace-does-not-exist.txt"
        self.record("e", trace=str(missing))
        self.assertIn("No trace opened", self.verify("e"))
        self.assertFalse(missing.exists())

    def test_read_only_missing_ledger_and_absent_parent_do_not_create_files(self):
        self.code(2, "resume")
        self.assertFalse(self.path.exists())
        self.path = self.path.parent / "not-created" / "test.json"
        self.code(2, "start", "--goal", "a", "--scope", "b", "--accept", "c", "--stop", "d")
        self.assertFalse(self.path.parent.exists())


if __name__ == "__main__":
    unittest.main()
