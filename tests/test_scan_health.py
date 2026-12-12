import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills" / "project-doctor"
sys.path.insert(0, str(ROOT / "scripts"))

import scan_health  # noqa: E402


class ScanHealthTest(unittest.TestCase):
    def test_python_complexity_nesting_params_and_empty_except(self) -> None:
        code = (
            "class Demo:\n"
            "    def work(self, a, b, c, d, e, f, g):\n"
            "        if a and b:\n"
            "            for x in c:\n"
            "                if x > 0:\n"
            "                    try:\n"
            "                        return d\n"
            "                    except ValueError:\n"
            "                        pass\n"
            "        return e\n"
        )
        metrics, empty_excepts = scan_health.analyze_python_file("demo.py", code)
        self.assertEqual(empty_excepts, 1)
        self.assertEqual(len(metrics), 1)
        m = metrics[0]
        self.assertEqual(m.name, "work")
        self.assertEqual(m.params, 7)
        self.assertGreaterEqual(m.cc, 6)
        self.assertEqual(m.nesting, 4)

    def test_java_metrics_ignore_strings_and_comments(self) -> None:
        code = (
            "public class Sample {\n"
            "    // if (fake) { while (fake) {} }\n"
            "    public int calc(int a, int b, int c, int d, int e, int f, int g) {\n"
            "        String s = \"if (x && y) { }\";\n"
            "        if (a > 0 && b > 0) {\n"
            "            for (int i = 0; i < c; i++) {\n"
            "                if (i == d) { return i; }\n"
            "            }\n"
            "        }\n"
            "        try { return e; } catch (Exception ex) { }\n"
            "    }\n"
            "}\n"
        )
        metrics, empty_catches = scan_health.analyze_c_family_file("Sample.java", code)
        self.assertEqual(empty_catches, 1)
        self.assertEqual(len(metrics), 1)
        m = metrics[0]
        self.assertEqual(m.name, "calc")
        self.assertEqual(m.params, 7)
        self.assertEqual(m.cc, 6)
        self.assertEqual(m.nesting, 3)

    def test_repository_scan_thresholds_ignores_and_docs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "src").mkdir()
            (repo / "tests").mkdir()
            (repo / "node_modules").mkdir()
            (repo / "src" / "long_mod.py").write_text("x = 1\n" * 350, encoding="utf-8")
            (repo / "tests" / "test_mod.py").write_text("assert True\n" * 50, encoding="utf-8")
            (repo / "node_modules" / "ignored.js").write_text("var a = 1;\n" * 900, encoding="utf-8")
            (repo / "AGENTS.md").write_text("Read `missing.md` and `README.md`.\n", encoding="utf-8")
            (repo / "CLAUDE.md").write_text("Read `missing.md` and `README.md`.\n", encoding="utf-8")
            (repo / "README.md").write_text("# Demo\n| a | " + ("x" * 320) + " |\n", encoding="utf-8")

            data = scan_health.scan_repository(scan_health.ScanConfig(root=repo))
            self.assertEqual(data["files"]["main_count"], 1)
            self.assertEqual(data["files"]["test_count"], 1)
            self.assertEqual(data["files"]["main_over_gray"], 1)
            self.assertEqual(data["files"]["main_over_red"], 0)
            self.assertEqual(data["docs"]["entry_links"]["CLAUDE.md"], "duplicate")
            self.assertEqual(data["docs"]["broken_entry_refs"], ["missing.md"])
            self.assertEqual(len(data["docs"]["bloated_md_lines"]), 1)
            self.assertTrue(data["docs"]["bloated_md_lines"][0]["is_table"])

    def test_entry_links_and_missing_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
            (root / "GEMINI.md").write_text("Read [rules](./AGENTS.md)", encoding="utf-8")
            self.assertEqual(scan_health.scan_docs(root)["broken_entry_refs"], ["AGENTS.md"])
            (root / "AGENTS.md").write_text("# Rules", encoding="utf-8")
            docs = scan_health.scan_docs(root)
            self.assertEqual(docs["entry_links"], {"CLAUDE.md": "import", "GEMINI.md": "link"})
            self.assertEqual(docs["broken_entry_refs"], [])

    def test_invalid_scope_is_not_a_clean_scan(self) -> None:
        for scope in ("..", "missing"):
            with self.assertRaises(ValueError):
                scan_health.scan_repository(scan_health.ScanConfig(root=ROOT, scope=scope))

    def test_standalone_checkout_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            doctor = shutil.copytree(ROOT, base / "isolated doctor")
            repo = shutil.copytree(ROOT.parents[1] / "template", base / "worker")
            (repo / "src").mkdir()
            (repo / "src" / "one.py").write_text("x = 1", encoding="utf-8")
            (repo / "other.py").write_text("y = 2", encoding="utf-8")
            before = {p: p.read_bytes() for p in repo.rglob("*") if p.is_file()}
            result = subprocess.run(
                [sys.executable, "-I", "-S", "-X", "utf8", str(doctor / "scripts/scan_health.py"),
                 ".", "--scope", "src", "--format", "json"],
                cwd=repo, capture_output=True, check=True, timeout=15,
            )
            data = json.loads(result.stdout)
            self.assertEqual(data["files"]["main_count"], 1)
            self.assertEqual(data["docs"]["entry_links"], {"CLAUDE.md": "import"})
            self.assertEqual(data["docs"]["broken_entry_refs"], [])
            self.assertEqual(before, {p: p.read_bytes() for p in repo.rglob("*") if p.is_file()})

    def test_cli_json_output(self) -> None:
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "scan_health.py"), str(ROOT), "--format", "json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=dict(os.environ, PYTHONIOENCODING="utf-8"),
            check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        payload = json.loads(res.stdout)
        self.assertIn("files", payload)
        self.assertIn("methods", payload)


if __name__ == "__main__":
    unittest.main()
