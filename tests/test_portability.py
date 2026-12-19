from pathlib import Path
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

from finishbench.doctor import CATALOG

ROOT = CATALOG.parent


class PortabilityTests(unittest.TestCase):
    def doctor(self, skills, *names, extra=()):
        return subprocess.run(
            [sys.executable, "-B", "-m", "finishbench", *extra, "doctor",
             "--skills-root", str(skills), *[item for name in names for item in ("--skill", name)]],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )

    def test_matching_copy_and_unchanged_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "skill-lens" / "SKILL.md"
            skill.parent.mkdir()
            content = (CATALOG / "skill-lens" / "SKILL.md").read_text(encoding="utf-8")
            clean = content.replace("\n", "\r\n").encode("utf-8")
            skill.write_bytes(clean)
            result = self.doctor(root, "skill-lens")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("skill-lens: matching", result.stdout)
            self.assertIn("client discovery and activation not tested", result.stdout)
            self.assertEqual(skill.read_bytes(), clean)
            self.assertEqual(list(skill.parent.iterdir()), [skill])

    def test_missing_changed_and_oversized_are_not_matching(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, content in (("skill-lens", b"changed"), ("fault-compass", b"x" * (256 * 1024 + 1))):
                path = root / name / "SKILL.md"
                path.parent.mkdir()
                path.write_bytes(content)
            result = self.doctor(root, "skill-lens", "branch-harbor", "fault-compass")
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn("skill-lens: different", result.stdout)
            self.assertIn("branch-harbor: missing", result.stdout)
            self.assertIn("fault-compass: invalid", result.stdout)

    def test_invalid_names_and_ledger_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("../skill-lens", "nonexistent"):
                self.assertEqual(self.doctor(tmp, name).returncode, 2)
            ledger = Path(tmp) / "ledger.json"
            self.assertEqual(self.doctor(tmp, "skill-lens", extra=("--ledger", str(ledger))).returncode, 2)
            self.assertFalse(ledger.exists())

    def test_link_outside_explicit_root_is_not_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "skills"
            skill = root / "skill-lens" / "SKILL.md"
            skill.parent.mkdir(parents=True)
            outside = Path(tmp) / "outside.md"
            outside.write_bytes((CATALOG / "skill-lens" / "SKILL.md").read_bytes())
            try:
                os.symlink(outside, skill)
            except OSError as exc:
                self.skipTest(f"symlink creation unavailable: {exc}")
            result = self.doctor(root, "skill-lens")
            self.assertEqual(result.returncode, 1)
            self.assertIn("skill-lens: invalid", result.stdout)

    def test_reference_workflows_have_unique_skill_and_paired_trials(self):
        expected = {
            "brainstorming", "diagnosing-superpowers", "dispatching-parallel-agents",
            "executing-plans", "finishing-a-development-branch", "receiving-code-review",
            "requesting-code-review", "subagent-driven-development", "systematic-debugging",
            "test-driven-development", "using-git-worktrees", "using-superpowers",
            "verification-before-completion", "writing-plans", "writing-skills",
        }
        guide = (ROOT / "docs" / "SKILL-EVOLUTION.md").read_text(encoding="utf-8")
        rows = re.findall(
            r"^\| `([\w-]+)` \| \[[^\]]+\]\(\.\./skills/([\w-]+)/SKILL\.md\) "
            r"\| ([^|]+) \| ([^|]+) \|$", guide, re.MULTILINE,
        )
        self.assertEqual(len(rows), len(expected))
        self.assertEqual({source for source, *_ in rows}, expected)
        self.assertEqual(len({slug for _, slug, *_ in rows}), len(rows))
        for _, slug, positive, negative in rows:
            self.assertTrue((CATALOG / slug / "SKILL.md").is_file(), slug)
            self.assertTrue(positive.strip())
            self.assertTrue(negative.strip())
            self.assertNotEqual(positive.strip(), negative.strip())

    def test_packaging_reads_one_catalog_without_automatic_actions(self):
        versions = set()
        for relative in ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
                         ".antigravity-plugin/plugin.json", "gemini-extension.json",
                         ".cursor-plugin/plugin.json", ".devin-plugin/plugin.json",
                         ".kimi-plugin/plugin.json", ".muse-plugin/plugin.json", "package.json"):
            with self.subTest(relative=relative):
                meta = json.loads((ROOT / relative).read_text(encoding="utf-8"))
                self.assertEqual(meta["name"], "finishbench")
                versions.add(meta["version"])
                self.assertFalse(meta.keys() & {"hooks", "mcpServers", "contextFileName"})
                if "skills" in meta:
                    self.assertEqual((ROOT / meta["skills"]).resolve(), CATALOG)
        self.assertEqual(len(versions), 1, "Plugin package versions drifted")
        pi = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertTrue(pi["private"])
        self.assertEqual(pi["pi"], {"skills": ["./skills"]})
        self.assertFalse(pi.keys() & {"scripts", "dependencies", "devDependencies"})
        muse = json.loads((ROOT / ".muse-plugin/plugin.json").read_text(encoding="utf-8"))
        expected = [{"id": p.parent.name, "path": p.relative_to(ROOT).as_posix()}
                    for p in sorted(CATALOG.glob("*/SKILL.md"))]
        self.assertEqual(muse["capabilities"], {"skills": expected, "commands": [],
                                                "hooks": [], "mcpServers": [], "reminders": []})
        for path in CATALOG.glob("*/SKILL.md"):
            self.assertTrue(path.read_text(encoding="utf-8").startswith("---\nname: " + path.parent.name + "\n"))
