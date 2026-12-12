#!/usr/bin/env python3
"""Behavior tests for tools/ketchup.py."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KETCHUP_DIR = ROOT / "skills" / "ketchup" / "scripts"
KETCHUP_PY = KETCHUP_DIR / "ketchup.py"
sys.path.insert(0, str(KETCHUP_DIR))
import ketchup  # noqa: E402


def _git(cwd: Path, *args: str) -> None:
    res = subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return res


class TestKetchup(unittest.TestCase):
    def test_collects_git_l2ec_and_screenshots(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            _git(repo, "init")
            _git(repo, "config", "user.email", "test@example.com")
            _git(repo, "config", "user.name", "Test")

            (repo / "app.py").write_text("print('hi')\n", encoding="utf-8")
            _git(repo, "add", "app.py")
            _git(repo, "commit", "-m", "feat: initial app")

            # Make working tree dirty
            (repo / "app.py").write_text("print('hello')\n", encoding="utf-8")

            # Add .l2ec/current.md and an ADR
            l2ec_dir = repo / ".l2ec"
            (l2ec_dir / "adr").mkdir(parents=True)
            (l2ec_dir / "current.md").write_text(
                "# Ship audio mixer\n\n- [x] Play clip\n- [ ] Export wav\n- [ ] Adjust volume\n",
                encoding="utf-8",
            )
            (l2ec_dir / "adr" / "D001-use-polling.md").write_text("# Polling\nGateway drops WS.\n", encoding="utf-8")

            # Add screenshots (one inside node_modules that must be skipped)
            shots = repo / "shots"
            shots.mkdir()
            old_img = shots / "old.png"
            new_img = shots / "new.png"
            old_img.write_bytes(b"fake")
            time.sleep(0.02)
            new_img.write_bytes(b"fake2")
            os.utime(old_img, (1000, 1000))
            os.utime(new_img, (2000, 2000))

            nm = repo / "node_modules" / "pkg"
            nm.mkdir(parents=True)
            (nm / "ignored.png").write_bytes(b"ignore")

            data = ketchup.collect(repo, commits_limit=5, screenshots_limit=5)
            self.assertTrue(data["git"]["is_git"])
            self.assertGreaterEqual(data["git"]["dirty_count"], 1)
            self.assertIn(" M app.py", data["git"]["dirty_files"])
            self.assertEqual(len(data["git"]["commits"]), 1)
            self.assertEqual(data["git"]["commits"][0]["subject"], "feat: initial app")

            self.assertTrue(data["l2ec"]["has_current"])
            self.assertEqual(data["l2ec"]["goal"], "Ship audio mixer")
            self.assertEqual(data["l2ec"]["done"], 1)
            self.assertEqual(data["l2ec"]["todo"], 2)
            self.assertEqual(data["l2ec"]["adrs"], ["D001-use-polling.md"])

            self.assertEqual(data["recent_screenshots"], ["shots/new.png", "shots/old.png"])

            md = ketchup.render_markdown(data)
            self.assertIn("Ship audio mixer", md)
            self.assertIn("shots/new.png", md)

    def test_spec_discovery_keeps_supporting_text_out_of_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / ".l2ec"
            (docs / "adr").mkdir(parents=True)
            for name in ("spec.md", "adr/D001-clock.md", "work-log.tsv"):
                (docs / name).write_text("unrelated details", encoding="utf-8")
            for has_ticket in (False, True):
                if has_ticket:
                    (docs / "current.md").write_text("# Export", encoding="utf-8")
                data = ketchup.collect(root)
                summary = ketchup.render_markdown(data)
                self.assertIn(".l2ec/spec.md", summary)
                self.assertIn("D001-clock.md", summary)
                self.assertEqual("Export" in summary, has_ticket)
                self.assertNotIn("unrelated details", json.dumps(data))

    def test_snapshot_limits_noise_and_preserves_staged_changes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _git(root, "init")
            adr = root / ".l2ec" / "adr"
            adr.mkdir(parents=True)
            for i in range(25):
                (adr / f"D{i:03d}.md").write_text("private rationale", encoding="utf-8")
            _git(root, "add", ".l2ec")
            small = ketchup.collect(root)
            full = ketchup.collect(root, details=True)
            self.assertEqual(len(small["l2ec"]["adrs"]), 5)
            self.assertEqual(small["l2ec"]["adrs_omitted"], 20)
            self.assertEqual(len(full["l2ec"]["adrs"]), 25)
            self.assertNotIn("D000.md", small["git"]["staged_stat"])
            self.assertIn("D000.md", full["git"]["staged_stat"])
            summary = ketchup.render_markdown(small)
            self.assertIn("Staged Diff Stat", summary)
            self.assertIn("20 of 25", summary)
            self.assertIn("--details", summary)
            self.assertNotIn("private rationale", json.dumps(full))

    def test_unborn_git_repo_detected_gracefully(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            _git(repo, "init")
            (repo / "README.md").write_text("# New\n", encoding="utf-8")
            data = ketchup.collect(repo)
            self.assertTrue(data["git"]["is_git"])
            self.assertTrue(data["git"]["branch"])
            self.assertEqual(data["git"]["commits"], [])
            self.assertIn("?? README.md", data["git"]["dirty_files"])

    def test_cli_json_and_missing_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            res = subprocess.run(
                [sys.executable, str(KETCHUP_PY), "--root", tmp, "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            payload = json.loads(res.stdout)
            self.assertFalse(payload["git"]["is_git"])

            missing = Path(tmp) / "does-not-exist"
            bad = subprocess.run(
                [sys.executable, str(KETCHUP_PY), "--root", str(missing)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(bad.returncode, 1)


if __name__ == "__main__":
    unittest.main()
