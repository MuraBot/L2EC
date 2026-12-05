#!/usr/bin/env python3
"""Structural integrity tests for L2EC (no prose/sentence-length policing)."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?$")
REF_PATH_RE = re.compile(r"`((?:playbooks|skills|addons|tools)/[A-Za-z0-9._/-]+)`")


def _parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        raise AssertionError(f"{path.relative_to(ROOT)} missing YAML frontmatter")
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        raise AssertionError(f"{path.relative_to(ROOT)} unclosed YAML frontmatter")
    data: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"')
    return data


class TestL2ECStructure(unittest.TestCase):
    def test_plugin_manifest_and_referenced_files_exist(self) -> None:
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "l2ec")
        self.assertRegex(manifest["version"], SEMVER_RE)
        listed = [manifest["entry"], *manifest["playbooks"], *manifest["skills"], *manifest["addons"]]
        for rel in listed:
            self.assertTrue((ROOT / rel).is_file(), f"Missing manifest path: {rel}")

    def test_all_markdown_links_and_skill_refs_resolve(self) -> None:
        docs = [ROOT / "SKILL.md", *sorted((ROOT / "playbooks").glob("*.md")), *sorted((ROOT / "skills").glob("*/SKILL.md"))]
        for doc in docs:
            text = doc.read_text(encoding="utf-8")
            for match in REF_PATH_RE.finditer(text):
                rel = match.group(1)
                self.assertTrue(
                    (ROOT / rel).exists(),
                    f"{doc.relative_to(ROOT)} references missing path `{rel}`",
                )

    def test_lazy_skills_have_disable_model_invocation(self) -> None:
        root_fm = _parse_frontmatter(ROOT / "SKILL.md")
        self.assertEqual(root_fm.get("name"), "l2ec")
        self.assertTrue(root_fm.get("description"))

        lazy_files = [*sorted((ROOT / "skills").glob("*/SKILL.md")), *sorted((ROOT / "addons").glob("*/SKILL.md"))]
        self.assertEqual(len(lazy_files), 11, "Expected 10 skills + 1 optional addon")
        for skill_md in lazy_files:
            fm = _parse_frontmatter(skill_md)
            self.assertEqual(
                fm.get("name"),
                skill_md.parent.name,
                f"Skill name mismatch in {skill_md.relative_to(ROOT)}",
            )
            self.assertTrue(fm.get("description"), f"Empty description in {skill_md.relative_to(ROOT)}")
            self.assertEqual(
                fm.get("disable-model-invocation"),
                "true",
                f"{skill_md.relative_to(ROOT)} must default to lazy loading (disable-model-invocation: true)",
            )

    def test_lean_file_sizes_and_single_source_template(self) -> None:
        self.assertLessEqual(len((ROOT / "SKILL.md").read_text(encoding="utf-8").splitlines()), 90)
        for pb in (ROOT / "playbooks").glob("*.md"):
            lines = len(pb.read_text(encoding="utf-8").splitlines())
            self.assertLessEqual(lines, 80, f"{pb.name} bloated to {lines} lines")
        for sk in (ROOT / "skills").glob("*/SKILL.md"):
            lines = len(sk.read_text(encoding="utf-8").splitlines())
            self.assertLessEqual(lines, 80, f"{sk.parent.name}/SKILL.md bloated to {lines} lines")

        tpl_agents = (ROOT / "template" / "AGENTS.md").read_text(encoding="utf-8").splitlines()
        tpl_claude = (ROOT / "template" / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
        self.assertLessEqual(len(tpl_agents), 40)
        self.assertLessEqual(len(tpl_claude), 5)
        self.assertIn("AGENTS.md", "\n".join(tpl_claude))

    def test_no_utf8_bom_in_repo_files(self) -> None:
        for ext in ("*.py", "*.md", "*.json", "*.tsv"):
            for path in ROOT.rglob(ext):
                if ".git" in path.parts or "__pycache__" in path.parts:
                    continue
                raw = path.read_bytes()
                self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"Unexpected UTF-8 BOM in {path.relative_to(ROOT)}")

    def test_no_machine_specific_windows_paths(self) -> None:
        win_abs = re.compile(r"[A-Za-z]:\\")
        for ext in ("*.md", "*.json"):
            for path in ROOT.rglob(ext):
                if ".git" in path.parts:
                    continue
                text = path.read_text(encoding="utf-8")
                self.assertIsNone(
                    win_abs.search(text),
                    f"Machine-specific Windows path found in {path.relative_to(ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
