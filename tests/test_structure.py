#!/usr/bin/env python3
"""Structural integrity tests for L2EC (no prose/sentence-length policing)."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
ROUTER_DIR = SKILLS_DIR / "l2ec"
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?$")
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REL_REF_RE = re.compile(r"`((?:\.\./|\./)[A-Za-z0-9._/-]+)`")
ALLOWED_PLUGIN_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}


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
        unknown = sorted(set(manifest) - ALLOWED_PLUGIN_KEYS)
        self.assertEqual(
            unknown,
            [],
            f"plugin.json has unsupported top-level fields (dropped by agy loader): {unknown}",
        )
        self.assertEqual(manifest["name"], "l2ec")
        self.assertRegex(manifest["version"], SEMVER_RE)
        self.assertTrue(manifest.get("description"))
        prompts = manifest.get("suggestedPrompts", [])
        self.assertLessEqual(len(prompts), 3, "suggestedPrompts should have at most 3 entries")
        if manifest.get("logo"):
            self.assertTrue((ROOT / manifest["logo"]).is_file(), f"Missing logo: {manifest['logo']}")
        claude_manifest = ROOT / ".claude-plugin" / "plugin.json"
        if claude_manifest.is_file():
            cm = json.loads(claude_manifest.read_text(encoding="utf-8"))
            self.assertEqual(cm.get("version"), manifest["version"], ".claude-plugin/plugin.json version drift")
            self.assertEqual(
                (ROOT / ".claude-plugin" / "icon.png").read_bytes(),
                (ROOT / "assets" / "icon.png").read_bytes(),
                ".claude-plugin/icon.png drifted from assets/icon.png",
            )
        self.assertTrue((ROUTER_DIR / "SKILL.md").is_file())
        self.assertEqual(
            sorted(p.name for p in (ROUTER_DIR / "playbooks").glob("*.md")),
            ["1-align.md", "2-build.md", "3-gate.md", "4-correct.md"],
        )
        actual_skills = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
        self.assertEqual(len(actual_skills), 18)

    def test_agy_plugin_validate_strict_if_installed(self) -> None:
        agy = shutil.which("agy")
        if not agy:
            self.skipTest("agy CLI not installed in this environment")
        res = subprocess.run(
            [agy, "plugin", "validate", str(ROOT), "--strict"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
            check=False,
        )
        self.assertEqual(res.returncode, 0, f"agy plugin validate --strict failed:\n{res.stdout}\n{res.stderr}")

    def test_all_relative_references_resolve(self) -> None:
        docs = [
            *sorted(SKILLS_DIR.glob("*/SKILL.md")),
            *sorted((ROUTER_DIR / "playbooks").glob("*.md")),
            ROOT / "evals" / "README.md",
        ]
        for doc in docs:
            text = doc.read_text(encoding="utf-8")
            for match in REL_REF_RE.finditer(text):
                rel = match.group(1)
                resolved = (doc.parent / rel).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"{doc.relative_to(ROOT)} references missing path `{rel}` -> {resolved}",
                )

    def test_skills_frontmatter_and_codex_lazy_guards(self) -> None:
        router_fm = _parse_frontmatter(ROUTER_DIR / "SKILL.md")
        self.assertEqual(router_fm.get("name"), "l2ec")
        self.assertTrue(router_fm.get("description"))

        lazy_files = sorted(p for p in SKILLS_DIR.glob("*/SKILL.md") if p.parent.name != "l2ec")
        self.assertEqual(len(lazy_files), 17, "Expected 17 lazy skills alongside l2ec router")

        for skill_md in lazy_files:
            fm = _parse_frontmatter(skill_md)
            slug = skill_md.parent.name
            self.assertRegex(slug, SKILL_NAME_RE)
            self.assertEqual(fm.get("name"), slug, f"Skill name mismatch in {skill_md.relative_to(ROOT)}")
            self.assertTrue(fm.get("description"), f"Empty description in {skill_md.relative_to(ROOT)}")
            self.assertEqual(
                fm.get("disable-model-invocation"),
                "true",
                f"{skill_md.relative_to(ROOT)} must set disable-model-invocation: true",
            )
            openai_yaml = skill_md.parent / "agents" / "openai.yaml"
            self.assertTrue(openai_yaml.is_file(), f"Missing Codex guard: {openai_yaml.relative_to(ROOT)}")
            yaml_text = openai_yaml.read_text(encoding="utf-8")
            self.assertIn("allow_implicit_invocation: false", yaml_text)

    def test_lean_file_sizes_and_single_source_template(self) -> None:
        self.assertLessEqual(len((ROUTER_DIR / "SKILL.md").read_text(encoding="utf-8").splitlines()), 90)
        for pb in (ROUTER_DIR / "playbooks").glob("*.md"):
            lines = len(pb.read_text(encoding="utf-8").splitlines())
            self.assertLessEqual(lines, 80, f"{pb.name} bloated to {lines} lines")
        for sk in SKILLS_DIR.glob("*/SKILL.md"):
            lines = len(sk.read_text(encoding="utf-8").splitlines())
            self.assertLessEqual(lines, 80, f"{sk.parent.name}/SKILL.md bloated to {lines} lines")

        tpl_agents = (ROOT / "template" / "AGENTS.md").read_text(encoding="utf-8").splitlines()
        tpl_claude = (ROOT / "template" / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
        self.assertLessEqual(len(tpl_agents), 40)
        self.assertLessEqual(len(tpl_claude), 5)
        self.assertIn("AGENTS.md", "\n".join(tpl_claude))

    def test_checkout_rules_ship_with_router(self) -> None:
        template = (ROOT / "template/AGENTS.md").read_bytes()
        self.assertEqual((ROUTER_DIR / "assets/AGENTS.md").read_bytes(), template)
        for section in (b"## Engineering", b"## Resume & Delegate", b"## Run & Verify"):
            self.assertIn(section, template)
        build = (ROUTER_DIR / "playbooks/2-build.md").read_text(encoding="utf-8")
        self.assertIn("../assets/AGENTS.md", build)
        for field in ("Checkout / cwd:", "Read first:", "Task and allowed paths:", "Accept when:", "Verify:", "Return:"):
            self.assertIn(field, build)
        gate = (ROUTER_DIR / "playbooks/3-gate.md").read_text(encoding="utf-8")
        self.assertIn("../../project-doctor/SKILL.md", gate)
        self.assertIn("../project-doctor/SKILL.md", (ROUTER_DIR / "SKILL.md").read_text(encoding="utf-8"))

    def test_no_utf8_bom_or_machine_paths(self) -> None:
        win_abs = re.compile(r"[A-Za-z]:\\")
        for ext in ("*.py", "*.md", "*.json", "*.tsv", "*.yaml"):
            for path in ROOT.rglob(ext):
                if ".git" in path.parts or "__pycache__" in path.parts:
                    continue
                raw = path.read_bytes()
                self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"Unexpected UTF-8 BOM in {path.relative_to(ROOT)}")
                if path.suffix in (".md", ".json", ".yaml"):
                    text = raw.decode("utf-8")
                    self.assertIsNone(
                        win_abs.search(text),
                        f"Machine-specific Windows path found in {path.relative_to(ROOT)}",
                    )


if __name__ == "__main__":
    unittest.main()
