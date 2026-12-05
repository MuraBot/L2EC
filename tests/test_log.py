#!/usr/bin/env python3
"""Behavior tests for addons/show-me-your-work/log.py."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "skills" / "show-me-your-work" / "scripts"
LOG_PY = LOG_DIR / "log.py"
sys.path.insert(0, str(LOG_DIR))
import log as worklog  # noqa: E402


class TestWorkLog(unittest.TestCase):
    def test_append_only_sanitizes_and_guards_formulas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tsv = Path(tmp) / ".l2ec" / "work-log.tsv"
            worklog.append_entry(
                tsv,
                action="reverted\tbad\nrender",
                why="=SUM(A1:A2) blank canvas",
                evidence="shots/check.png; exit=1",
                next_step="+rerun verify",
                timestamp="2026-12-05T01:00:00Z",
            )
            worklog.append_entry(
                tsv,
                action="fixed canvas resize",
                why="dpr scaling was missing",
                evidence="commit abc1234",
                next_step="run taste-gate",
                timestamp="2026-12-05T01:10:00Z",
            )

            lines = tsv.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 3)
            self.assertEqual(lines[0], "timestamp\taction\twhy\tevidence\tnext")

            cols1 = lines[1].split("\t")
            self.assertEqual(len(cols1), 5)
            self.assertEqual(cols1[1], "reverted bad render")
            self.assertEqual(cols1[2], "'=SUM(A1:A2) blank canvas")
            self.assertEqual(cols1[4], "'+rerun verify")

            cols2 = lines[2].split("\t")
            self.assertEqual(cols2[3], "commit abc1234")

    def test_rejects_prose_paragraph_evidence_and_empty_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tsv = Path(tmp) / "work-log.tsv"
            with self.assertRaises(ValueError):
                worklog.append_entry(
                    tsv,
                    action="did thing",
                    why="needed",
                    evidence="a" * 201,
                    next_step="-",
                )
            with self.assertRaises(ValueError):
                worklog.append_entry(
                    tsv,
                    action=" ",
                    why="needed",
                    evidence="commit 123",
                    next_step="-",
                )

    def test_cli_end_to_end(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tsv = Path(tmp) / "work-log.tsv"
            res = subprocess.run(
                [
                    sys.executable,
                    str(LOG_PY),
                    "--file",
                    str(tsv),
                    "--action",
                    "ran suite",
                    "--why",
                    "verify build",
                    "--evidence",
                    "pytest exit=0 (12 passed)",
                    "--next",
                    "ship",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue(tsv.is_file())
            self.assertEqual(len(tsv.read_text(encoding="utf-8").splitlines()), 2)


if __name__ == "__main__":
    unittest.main()
