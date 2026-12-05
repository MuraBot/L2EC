#!/usr/bin/env python3
"""Zero-token deterministic project status collector for L2EC ketchup.

Usage:
    python tools/ketchup.py --root .
    python tools/ketchup.py --root . --commits 8 --screenshots 5 --json

Uses only the Python 3 standard library.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git",
    "node_modules",
    "build",
    ".gradle",
    "dist",
    "run",
    "__pycache__",
    ".venv",
    "venv",
    ".pytest_cache",
    ".ruff_cache",
}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def _run_git(root: Path, args: list[str]) -> str | None:
    try:
        res = subprocess.run(
            ["git", *args],
            cwd=str(root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None
    if res.returncode != 0:
        return None
    return res.stdout.rstrip("\r\n")


def _collect_git(root: Path, commits_limit: int) -> dict:
    inside = _run_git(root, ["rev-parse", "--is-inside-work-tree"])
    if inside != "true":
        return {"is_git": False}

    branch = (
        _run_git(root, ["branch", "--show-current"])
        or _run_git(root, ["symbolic-ref", "--short", "HEAD"])
        or _run_git(root, ["rev-parse", "--abbrev-ref", "HEAD"])
        or "(unborn)"
    )

    status_raw = _run_git(root, ["status", "--short"]) or ""
    dirty_lines = [line for line in status_raw.splitlines() if line.strip()]

    log_raw = _run_git(
        root,
        ["log", f"-n{commits_limit}", "--pretty=format:%h\t%cs\t%s"],
    ) or ""
    commits = []
    for line in log_raw.splitlines():
        parts = line.split("\t", 2)
        if len(parts) == 3:
            commits.append({"sha": parts[0], "date": parts[1], "subject": parts[2]})

    diff_stat = _run_git(root, ["diff", "--stat"]) or ""
    staged_stat = _run_git(root, ["diff", "--cached", "--stat"]) or ""
    return {
        "is_git": True,
        "branch": branch,
        "dirty_count": len(dirty_lines),
        "dirty_files": dirty_lines[:20],
        "commits": commits,
        "diff_stat": diff_stat,
        "staged_stat": staged_stat,
    }


def _collect_l2ec(root: Path) -> dict:
    current = root / ".l2ec" / "current.md"
    info: dict = {"has_current": False, "goal": None, "done": 0, "todo": 0, "adrs": []}
    if current.is_file():
        text = current.read_text(encoding="utf-8", errors="replace")
        info["has_current"] = True
        for line in text.splitlines():
            stripped = line.strip()
            if info["goal"] is None and stripped.startswith("# "):
                info["goal"] = stripped[2:].strip()
            if re.match(r"^[-*]\s+\[[xX]\]\s+", stripped):
                info["done"] += 1
            elif re.match(r"^[-*]\s+\[\s\]\s+", stripped):
                info["todo"] += 1

    adr_dir = root / ".l2ec" / "adr"
    if adr_dir.is_dir():
        info["adrs"] = sorted(p.name for p in adr_dir.glob("*.md") if p.is_file())
    return info


def _collect_fusion(root: Path) -> dict:
    local_file = root / "fusion" / "local.json"
    config_file = root / "fusion" / "config.json"
    if not local_file.is_file() and not config_file.is_file():
        return {"present": False, "enabled": False}

    enabled = False
    model = None
    if local_file.is_file():
        try:
            local = json.loads(local_file.read_text(encoding="utf-8"))
            enabled = bool(local.get("enabled"))
            sidekick = local.get("sidekick") or {}
            model = sidekick.get("model") or local.get("model")
        except (ValueError, OSError):
            pass

    decisions_file = root / "fusion" / "decisions.md"
    decisions_lines = 0
    if decisions_file.is_file():
        decisions_lines = len(
            [ln for ln in decisions_file.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
        )
    return {
        "present": True,
        "enabled": enabled,
        "sidekick_model": model,
        "decisions_nonempty_lines": decisions_lines,
    }


def _collect_screenshots(root: Path, limit: int) -> list[str]:
    if limit <= 0:
        return []
    found: list[tuple[float, str]] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            ext = Path(fname).suffix.lower()
            if ext in IMAGE_EXTS:
                full = Path(dirpath) / fname
                try:
                    mtime = full.stat().st_mtime
                except OSError:
                    continue
                rel = full.relative_to(root).as_posix()
                found.append((mtime, rel))
    found.sort(key=lambda item: item[0], reverse=True)
    return [rel for _, rel in found[:limit]]


def collect(root: Path, commits_limit: int = 8, screenshots_limit: int = 5) -> dict:
    root = root.resolve()
    return {
        "root": str(root),
        "git": _collect_git(root, commits_limit),
        "l2ec": _collect_l2ec(root),
        "fusion": _collect_fusion(root),
        "recent_screenshots": _collect_screenshots(root, screenshots_limit),
    }


def render_markdown(data: dict) -> str:
    lines = [f"# Ketchup Snapshot: `{Path(data['root']).name}`"]
    git = data["git"]
    if git.get("is_git"):
        lines.append(f"- Branch: `{git['branch']}` | Dirty files: `{git['dirty_count']}`")
        if git["commits"]:
            lines.append("\n## Recent Commits")
            for c in git["commits"]:
                lines.append(f"- `{c['sha']}` ({c['date']}) {c['subject']}")
        if git["dirty_files"]:
            lines.append("\n## Working Tree")
            for item in git["dirty_files"]:
                lines.append(f"- `{item}`")
        if git["diff_stat"]:
            lines.append("\n## Unstaged Diff Stat\n```text\n" + git["diff_stat"] + "\n```")
    else:
        lines.append("- Git: not a git repository")

    l2ec = data["l2ec"]
    lines.append("\n## L2EC Ticket & ADRs")
    if l2ec["has_current"]:
        lines.append(f"- Active `.l2ec/current.md`: {l2ec['goal'] or '(untitled)'} — done `{l2ec['done']}`, todo `{l2ec['todo']}`")
    else:
        lines.append("- Active `.l2ec/current.md`: none")
    lines.append(f"- ADRs: {', '.join(l2ec['adrs']) if l2ec['adrs'] else 'none'}")

    fusion = data["fusion"]
    if fusion["present"]:
        state = "ON" if fusion["enabled"] else "OFF"
        model_part = f" | sidekick `{fusion['sidekick_model']}`" if fusion.get("sidekick_model") else ""
        lines.append(f"\n## lyfusion\n- Status: **{state}**{model_part} | `fusion/decisions.md` lines: `{fusion['decisions_nonempty_lines']}`")

    shots = data["recent_screenshots"]
    if shots:
        lines.append("\n## Recent Screenshots / Images")
        for s in shots:
            lines.append(f"- `{s}`")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(description="Collect concise project status for L2EC ketchup.")
    parser.add_argument("--root", default=".", help="Project root directory (default: .)")
    parser.add_argument("--commits", type=int, default=8, help="Max recent commits to show")
    parser.add_argument("--screenshots", type=int, default=5, help="Max recent images/screenshots to list")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.is_dir():
        print(f"Error: directory not found: {root}", file=sys.stderr)
        return 1

    data = collect(root, commits_limit=max(0, args.commits), screenshots_limit=max(0, args.screenshots))
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(data), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
