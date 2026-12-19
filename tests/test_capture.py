"""Exercise receipts on disposable real Git worktrees, never project data."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]


class CaptureTests(unittest.TestCase):
    def setUp(self):
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.box = Path(box.name)
        self.repo = self.box / "work"
        self.repo.mkdir()
        self.git("init", "-q")
        (self.repo / "app").mkdir()
        (self.repo / "app" / "fixture.txt").write_text("first", encoding="utf-8")
        self.git("add", "app")
        self.git("commit", "-m", "first")
        self.head = self.git("rev-parse", "HEAD").strip()
        self.receipt = self.box / "receipt.json"
        self.marker = self.box / "marker"
        self.env = dict(os.environ, PYTHONUTF8="1")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), "-c", "user.name=Fixture",
                                        "-c", "user.email=fixture@example.invalid",
                                        "-c", "commit.gpgsign=false", *args], text=True)

    def cli(self, mode, *args, root=None, project="app", head=None):
        return subprocess.run(
            [sys.executable, "-B", "-m", "finishbench.capture", mode, "--repo", str(root or self.repo),
             "--project", project, "--head", head or self.head, *args],
            cwd=SOURCE, env=self.env, text=True, capture_output=True, timeout=30,
        )

    def capture(self, code):
        run = self.cli("run", "--", sys.executable, "-c", code)
        if run.stdout:
            self.receipt.write_text(run.stdout, encoding="utf-8")
        return run

    def test_real_subproject_run_matches_and_does_not_execute_on_verify(self):
        run = self.capture("from pathlib import Path; assert Path('fixture.txt').read_text() == 'first'; print('test ran')")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("test ran", run.stderr)
        obj = json.loads(run.stdout)
        self.assertEqual((obj["head"], obj["entrypoint"], obj["exit_code"]), (self.head, "app", 0))
        result = self.cli("verify", "--receipt", str(self.receipt))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("test ran", result.stderr)

    def test_printed_pass_cannot_mask_process_failure(self):
        run = self.capture("print('all tests passed'); raise SystemExit(7)")
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertIn("all tests passed", run.stderr)
        self.assertEqual(json.loads(run.stdout)["exit_code"], 7)
        self.assertEqual(self.cli("verify", "--receipt", str(self.receipt)).returncode, 2)

    def test_same_head_in_another_worktree_or_entrypoint_is_not_equivalent(self):
        run = self.capture("assert True")
        self.assertEqual(run.returncode, 0, run.stderr)
        other = self.box / "other"
        self.git("worktree", "add", "--detach", str(other), self.head)
        self.assertEqual(self.cli("verify", "--receipt", str(self.receipt), root=other).returncode, 2)
        self.assertEqual(self.cli("verify", "--receipt", str(self.receipt), project=".").returncode, 2)

    def test_new_commit_and_dirty_worktree_invalidate_green(self):
        run = self.capture("assert True")
        self.assertEqual(run.returncode, 0, run.stderr)
        (self.repo / "app" / "fixture.txt").write_text("second", encoding="utf-8")
        self.assertEqual(self.cli("verify", "--receipt", str(self.receipt)).returncode, 2)
        self.git("add", "app")
        self.git("commit", "-m", "second")
        self.assertEqual(self.cli("verify", "--receipt", str(self.receipt)).returncode, 2)

    def test_wrong_revision_and_dirty_start_refuse_before_running(self):
        write_marker = "from pathlib import Path; Path(" + repr(str(self.marker)) + ").touch()"
        result = self.cli("run", "--", sys.executable, "-c", write_marker, head="0" * 40)
        self.assertEqual(result.returncode, 2, result.stderr)
        (self.repo / "untracked.txt").touch()
        result = self.cli("run", "--", sys.executable, "-c", write_marker)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse(self.marker.exists())

    def test_command_that_changes_checkout_cannot_create_a_passing_receipt(self):
        run = self.capture("from pathlib import Path; Path('changed.txt').touch(); print('green')")
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertFalse(self.receipt.exists())
        self.assertIn("green", run.stderr)
