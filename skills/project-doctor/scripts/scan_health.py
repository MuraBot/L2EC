#!/usr/bin/env python3
"""Read-only cross-language repository health scanner (Python 3 stdlib only)."""

from __future__ import annotations

import argparse
import ast
import collections
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

IGNORED_DIRS = {
    ".git", ".gradle", ".idea", ".vscode", ".next", ".nuxt", ".venv", "venv",
    ".pytest_cache", "__pycache__", "node_modules", "build", "dist", "target",
    "out", "coverage", "vendor", "run", "dispatch-logs", ".claude",
}

LANG_BY_EXT = {
    ".java": "java", ".kt": "kotlin", ".cs": "csharp",
    ".ts": "typescript", ".tsx": "typescript", ".js": "javascript", ".jsx": "javascript",
    ".py": "python", ".go": "go", ".rs": "rust",
    ".c": "c", ".cpp": "cpp", ".cc": "cpp", ".h": "c", ".hpp": "cpp",
}

TEST_PATH_RE = re.compile(
    r"(?:^|/)(?:test|tests|__tests__|spec|specs)/|(?:Test|Tests|Spec)\.[a-z]+$|\.(?:test|spec)\.[a-z]+$|^test_.*\.py$",
    re.IGNORECASE,
)

C_CONTROL_WORDS = {
    "if", "else", "for", "while", "switch", "catch", "return", "throw", "new",
    "super", "this", "assert", "case", "default", "record", "class", "interface",
    "enum", "struct", "synchronized", "try", "do", "yield", "await", "sizeof",
}


@dataclass
class MethodMetric:
    path: str
    line: int
    name: str
    length: int
    cc: int
    nesting: int
    params: int


@dataclass
class ScanConfig:
    root: Path
    scope: str = ""
    gray_lines: int = 300
    red_lines: int = 450
    test_red_lines: int = 800
    top_n: int = 10
    churn_days: int = 0


def strip_c_comments_and_strings(text: str) -> str:
    pattern = re.compile(
        r'//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`'
    )
    return pattern.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def split_params(raw: str) -> list[str]:
    text = raw.strip()
    if not text:
        return []
    parts, cur, depth = [], [], 0
    for ch in text:
        if ch in "<([":
            depth += 1
        elif ch in ">)]":
            depth = max(0, depth - 1)
        if ch == "," and depth == 0:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        parts.append("".join(cur).strip())
    return [p for p in parts if p and p != "void"]


def analyze_python_file(rel: str, text: str) -> tuple[list[MethodMetric], int]:
    metrics: list[MethodMetric] = []
    empty_excepts = 0
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return metrics, empty_excepts

    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                empty_excepts += 1
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            metrics.append(measure_python_func(rel, node))
    return metrics, empty_excepts


def measure_python_func(rel: str, node: ast.AST) -> MethodMetric:
    end = getattr(node, "end_lineno", node.lineno) or node.lineno
    length = max(1, end - node.lineno + 1)
    args = node.args
    params = len(args.posonlyargs) + len(args.args) + len(args.kwonlyargs)
    if args.args and args.args[0].arg in ("self", "cls"):
        params -= 1
    if args.vararg:
        params += 1
    if args.kwarg:
        params += 1
    cc, nesting = python_complexity(node)
    return MethodMetric(rel, node.lineno, node.name, length, cc, nesting, max(0, params))


def python_complexity(func_node: ast.AST) -> tuple[int, int]:
    cc = 1
    max_depth = 0
    branch_types = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.With, ast.AsyncWith, ast.Try)

    def walk(node: ast.AST, depth: int) -> None:
        nonlocal cc, max_depth
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            next_depth = depth
            if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.IfExp)):
                cc += 1
            elif isinstance(child, ast.BoolOp):
                cc += max(0, len(child.values) - 1)
            elif isinstance(child, ast.comprehension):
                cc += 1 + len(child.ifs)
            if isinstance(child, branch_types):
                next_depth = depth + 1
                if next_depth > max_depth:
                    max_depth = next_depth
            walk(child, next_depth)

    walk(func_node, 0)
    return cc, max_depth


def analyze_c_family_file(rel: str, text: str) -> tuple[list[MethodMetric], int]:
    cleaned = strip_c_comments_and_strings(text)
    empty_catches = len(re.findall(r"\bcatch\s*\([^)]*\)\s*\{\s*\}", cleaned))
    lines = cleaned.splitlines()
    metrics: list[MethodMetric] = []
    i, total = 0, len(lines)
    while i < total:
        sig = match_c_signature(lines, i)
        if sig is None:
            i += 1
            continue
        name, params, end_idx = sig
        body = "\n".join(lines[i : end_idx + 1])
        cc, nesting = c_body_complexity(body)
        metrics.append(MethodMetric(rel, i + 1, name, end_idx - i + 1, cc, nesting, len(params)))
        i = end_idx + 1
    return metrics, empty_catches


def match_c_signature(lines: list[str], start: int) -> tuple[str, list[str], int] | None:
    line = lines[start]
    stripped = line.lstrip()
    if not stripped or "(" not in line or stripped.startswith("@"):
        return None
    first_word = re.match(r"^(\w+)", stripped)
    if first_word and first_word.group(1) in C_CONTROL_WORDS:
        return None
    buf = line
    j = start
    while "{" not in buf and ";" not in buf and j + 1 < len(lines) and j - start < 5:
        j += 1
        buf += " " + lines[j].strip()
    if "{" not in buf or ";" in buf.split("{", 1)[0]:
        return None
    head = buf.split("{", 1)[0].strip()
    m = re.search(r"(\w+)\s*\(([^()]*)\)\s*(?:throws\s+[\w.,\s]+|const|override|final|:\s*[\w<>|&,\[\]\s?]+)?$", head)
    if not m or m.group(1) in C_CONTROL_WORDS:
        return None
    end_idx = find_matching_brace(lines, start)
    if end_idx is None:
        return None
    return m.group(1), split_params(m.group(2)), end_idx


def find_matching_brace(lines: list[str], start: int) -> int | None:
    depth = 0
    opened = False
    for idx in range(start, len(lines)):
        for ch in lines[idx]:
            if ch == "{":
                depth += 1
                opened = True
            elif ch == "}":
                depth -= 1
                if opened and depth == 0:
                    return idx
    return None


def c_body_complexity(body: str) -> tuple[int, int]:
    cc = 1
    cc += len(re.findall(r"\b(?:if|for|while|catch|case)\b", body))
    cc += len(re.findall(r"&&|\|\|", body))
    cc += len(re.findall(r"\?(?![.\s]*[>:])", body))
    depth, max_depth, started = 0, 0, False
    for ch in body:
        if ch == "{":
            if not started:
                started = True
            else:
                depth += 1
                max_depth = max(max_depth, depth)
        elif ch == "}" and depth > 0:
            depth -= 1
    return cc, max_depth


def detect_profiles(root: Path, lang_counts: dict[str, int]) -> list[str]:
    profiles: list[str] = []
    if (root / "package.json").exists():
        profiles.append("web/node")
    if (root / "build.gradle").exists() or (root / "build.gradle.kts").exists() or (root / "pom.xml").exists():
        gradle = ""
        for name in ("build.gradle", "build.gradle.kts"):
            if (root / name).exists():
                gradle += (root / name).read_text(encoding="utf-8", errors="ignore")
        if "neoforged" in gradle.lower() or "minecraftforge" in gradle.lower() or "fabric-loom" in gradle.lower():
            profiles.append("game/minecraft-mod")
        else:
            profiles.append("jvm")
    if (root / "pyproject.toml").exists() or (root / "requirements.txt").exists() or lang_counts.get("python", 0) > 0:
        profiles.append("python")
    if (root / "go.mod").exists():
        profiles.append("go")
    if (root / "Cargo.toml").exists():
        profiles.append("rust")
    if (root / "AGENTS.md").exists() or (root / "CLAUDE.md").exists() or (root / "GEMINI.md").exists() or (root / "progress.json").exists():
        profiles.append("agent-docs")
    return profiles or ["generic"]


def scan_md_bloat(root: Path, max_lines: int = 200, max_line_chars: int = 300, *, scope: Path | None = None) -> dict[str, object]:
    over_lines: list[dict[str, object]] = []
    bloated_lines: list[dict[str, object]] = []
    for dp, dns, fns in os.walk(scope or root):
        dns[:] = [d for d in dns if d not in IGNORED_DIRS]
        for fn in fns:
            if not fn.endswith(".md"):
                continue
            full = Path(dp) / fn
            rel = full.relative_to(root).as_posix()
            lines = full.read_text(encoding="utf-8", errors="ignore").splitlines()
            if len(lines) > max_lines:
                over_lines.append({"path": rel, "lines": len(lines)})
            for idx, ln in enumerate(lines, 1):
                if len(ln) > max_line_chars:
                    bloated_lines.append({"path": rel, "line": idx, "chars": len(ln), "is_table": ln.lstrip().startswith("|")})
    over_lines.sort(key=lambda x: -x["lines"])
    bloated_lines.sort(key=lambda x: -x["chars"])
    return {"md_over_200": over_lines[:10], "bloated_md_lines": bloated_lines[:10]}


def scan_docs(root: Path, scope: Path | None = None) -> dict[str, object]:
    contents = {}
    for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md"):
        path = root / name
        if path.is_file():
            contents[name] = path.read_text(encoding="utf-8-sig", errors="replace")

    links = {}
    missing = set()
    for name, text in contents.items():
        if name == "README.md":
            continue
        if name != "AGENTS.md":
            if re.search(r"(?m)^\s*@(?:\./)?AGENTS\.md\s*$", text):
                links[name] = "import"
            elif re.search(r"\]\((?:\./)?AGENTS\.md\)", text):
                links[name] = "link"
            elif text == contents.get("AGENTS.md"):
                links[name] = "duplicate"
            else:
                links[name] = "independent"
            if links[name] in {"import", "link"} and "AGENTS.md" not in contents:
                missing.add("AGENTS.md")
        for ref in re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|json|py|sh|gradle))`", text):
            if not (root / ref).exists():
                missing.add(ref)

    return {
        "entry_docs": {name: len(text.splitlines()) for name, text in contents.items()},
        "entry_links": links,
        "broken_entry_refs": sorted(missing),
        **scan_md_bloat(root, scope=scope),
    }


def run_git(root: Path, args: list[str]) -> str | None:
    try:
        res = subprocess.run(
            ["git", *args], cwd=str(root), capture_output=True, text=True, timeout=10, encoding="utf-8", errors="ignore"
        )
        return res.stdout if res.returncode == 0 else None
    except Exception:
        return None


def scan_git(root: Path, churn_days: int, top_n: int) -> dict[str, object]:
    if not (root / ".git").exists():
        return {"is_git_repo": False}
    branches_out = run_git(root, ["branch", "--list"]) or ""
    wt_out = run_git(root, ["worktree", "list"]) or ""
    result: dict[str, object] = {
        "is_git_repo": True,
        "local_branches": len([ln for ln in branches_out.splitlines() if ln.strip()]),
        "worktrees": len([ln for ln in wt_out.splitlines() if ln.strip()]),
    }
    if churn_days > 0:
        log_out = run_git(root, ["log", f"--since={churn_days}.days", "--name-only", "--pretty=format:"]) or ""
        counts = collections.Counter(ln.strip() for ln in log_out.splitlines() if ln.strip())
        result["churn_hotspots"] = [{"path": p, "commits": c} for p, c in counts.most_common(top_n)]
    return result


def percentile(sorted_vals: list[int], ratio: float) -> int:
    if not sorted_vals:
        return 0
    idx = min(len(sorted_vals) - 1, int(len(sorted_vals) * ratio))
    return sorted_vals[idx]


def count_above(values: list[int], threshold: int) -> int:
    return sum(1 for v in values if v > threshold)


def summarize_files(
    main_files: list[tuple[str, int, str]], test_files: list[tuple[str, int, str]], cfg: ScanConfig
) -> dict[str, object]:
    main_lens = sorted(x[1] for x in main_files)
    test_lens = sorted(x[1] for x in test_files)
    top = sorted(main_files, key=lambda x: -x[1])[: cfg.top_n]
    return {
        "main_count": len(main_files),
        "main_lines": sum(main_lens),
        "main_median": percentile(main_lens, 0.5),
        "main_p90": percentile(main_lens, 0.9),
        "main_max": main_lens[-1] if main_lens else 0,
        "main_over_gray": count_above(main_lens, cfg.gray_lines),
        "main_over_red": count_above(main_lens, cfg.red_lines),
        "test_count": len(test_files),
        "test_lines": sum(test_lens),
        "test_over_red": count_above(test_lens, cfg.test_red_lines),
        "top_main_files": [{"path": r, "lines": n} for r, n, _ in top],
    }


def summarize_methods(methods: list[MethodMetric], top_n: int) -> dict[str, object]:
    ccs = sorted(m.cc for m in methods)
    nests = sorted(m.nesting for m in methods)
    params = sorted(m.params for m in methods)
    return {
        "total": len(methods),
        "cc_p90": percentile(ccs, 0.9),
        "cc_max": ccs[-1] if ccs else 0,
        "cc_over_10": count_above(ccs, 10),
        "cc_over_15": count_above(ccs, 15),
        "nest_p90": percentile(nests, 0.9),
        "nest_max": nests[-1] if nests else 0,
        "nest_over_3": count_above(nests, 3),
        "nest_over_4": count_above(nests, 4),
        "params_p90": percentile(params, 0.9),
        "params_max": params[-1] if params else 0,
        "params_over_6": count_above(params, 6),
        "params_over_8": count_above(params, 8),
        "top_cc": [vars(m) for m in sorted(methods, key=lambda x: (-x.cc, -x.nesting))[:top_n]],
        "top_params": [vars(m) for m in sorted(methods, key=lambda x: (-x.params, -x.length))[:top_n]],
    }


def scan_repository(cfg: ScanConfig) -> dict[str, object]:
    target = (cfg.root / cfg.scope).resolve() if cfg.scope else cfg.root.resolve()
    if not target.is_relative_to(cfg.root.resolve()) or not target.is_dir():
        raise ValueError("Scope must be an existing directory within the repository")
    main_files: list[tuple[str, int, str]] = []
    test_files: list[tuple[str, int, str]] = []
    lang_counts: collections.Counter[str] = collections.Counter()
    methods: list[MethodMetric] = []
    todos, empty_catches = 0, 0

    for dp, dns, fns in os.walk(target):
        dns[:] = [d for d in dns if d not in IGNORED_DIRS]
        for fn in fns:
            lang = LANG_BY_EXT.get(Path(fn).suffix.lower())
            if not lang:
                continue
            rel = (Path(dp) / fn).relative_to(cfg.root.resolve()).as_posix()
            text = (Path(dp) / fn).read_text(encoding="utf-8", errors="ignore")
            is_test = bool(TEST_PATH_RE.search(rel))
            (test_files if is_test else main_files).append((rel, len(text.splitlines()), lang))
            lang_counts[lang] += 1
            if is_test:
                continue
            todos += len(re.findall(r"\b(?:TODO|FIXME|HACK|XXX)\b", text))
            ms, ec = analyze_python_file(rel, text) if lang == "python" else analyze_c_family_file(rel, text)
            methods.extend(ms)
            empty_catches += ec

    return {
        "root": str(cfg.root.resolve()),
        "scope": cfg.scope or ".",
        "profiles": detect_profiles(cfg.root.resolve(), dict(lang_counts)),
        "languages": dict(lang_counts.most_common()),
        "files": summarize_files(main_files, test_files, cfg),
        "methods": summarize_methods(methods, cfg.top_n),
        "hygiene": {"todo_fixme": todos, "empty_catches": empty_catches},
        "docs": scan_docs(cfg.root.resolve(), target),
        "git": scan_git(cfg.root.resolve(), cfg.churn_days, cfg.top_n),
    }


def format_text(data: dict[str, object], cfg: ScanConfig) -> str:
    f = data["files"]
    m = data["methods"]
    h = data["hygiene"]
    d = data["docs"]
    g = data["git"]
    lines = [
        f"ROOT: {data['root']} (scope={data['scope']})",
        f"PROFILES: {', '.join(data['profiles'])}",
        f"LANGUAGES: {data['languages']}",
        f"MAIN FILES: {f['main_count']} files, {f['main_lines']} lines "
        f"(median={f['main_median']}, p90={f['main_p90']}, max={f['main_max']}, "
        f">{cfg.gray_lines}={f['main_over_gray']}, >{cfg.red_lines}={f['main_over_red']})",
        f"TEST FILES: {f['test_count']} files, {f['test_lines']} lines (>{cfg.test_red_lines}={f['test_over_red']})",
        f"METHODS: {m['total']} total | CC p90={m['cc_p90']} max={m['cc_max']} (>10={m['cc_over_10']}, >15={m['cc_over_15']})"
        f" | Nest p90={m['nest_p90']} max={m['nest_max']} (>3={m['nest_over_3']}, >4={m['nest_over_4']})"
        f" | Params p90={m['params_p90']} max={m['params_max']} (>6={m['params_over_6']}, >8={m['params_over_8']})",
        f"HYGIENE: TODO/FIXME={h['todo_fixme']}, empty_catches={h['empty_catches']}",
        f"DOCS: entry={d['entry_docs']}, links={d['entry_links']}, broken_refs={d['broken_entry_refs']}, "
        f"md>200={len(d['md_over_200'])}, bloated_lines(>300c)={len(d['bloated_md_lines'])}",
        f"GIT: {g}",
        "TOP MAIN FILES:",
    ]
    for item in f["top_main_files"]:
        lines.append(f"  {item['lines']:4d}  {item['path']}")
    lines.append("TOP CYCLOMATIC COMPLEXITY:")
    for item in m["top_cc"]:
        lines.append(f"  CC={item['cc']:2d} nest={item['nesting']} params={item['params']:2d} {item['path']}:{item['line']} {item['name']}()")
    lines.append("TOP PARAMETERS:")
    for item in m["top_params"]:
        lines.append(f"  params={item['params']:2d} CC={item['cc']:2d} {item['path']}:{item['line']} {item['name']}()")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only cross-language repository health scanner.")
    parser.add_argument("root", nargs="?", default=".", help="Target repository directory")
    parser.add_argument("--scope", default="", help="Relative subdirectory to scan")
    parser.add_argument("--gray-lines", type=int, default=300)
    parser.add_argument("--red-lines", type=int, default=450)
    parser.add_argument("--test-red-lines", type=int, default=800)
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--churn-days", type=int, default=0)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()

    cfg = ScanConfig(
        root=Path(args.root),
        scope=args.scope,
        gray_lines=args.gray_lines,
        red_lines=args.red_lines,
        test_red_lines=args.test_red_lines,
        top_n=args.top,
        churn_days=args.churn_days,
    )
    if not cfg.root.exists():
        print(f"ERROR: path not found: {cfg.root}", file=sys.stderr)
        return 1
    try:
        data = scan_repository(cfg)
    except ValueError as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(data, indent=2))
    else:
        print(format_text(data, cfg))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
