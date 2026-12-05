#!/usr/bin/env python3
"""Append-only TSV logger for L2EC show-me-your-work addon.

Guarantees:
- UTC ISO-8601 timestamp
- Single-line cells (tabs/newlines sanitized)
- Spreadsheet formula-injection protection (=, +, -, @ prefixed with ')
- Rejects prose-paragraph evidence (> 200 chars) so evidence stays a pointer
"""
from __future__ import annotations

import argparse
import datetime
import re
import sys
from pathlib import Path

HEADER = "timestamp\taction\twhy\tevidence\tnext\n"
FORMULA_PREFIXES = ("=", "+", "-", "@")
MAX_EVIDENCE_CHARS = 200


def sanitize_cell(value: str) -> str:
    cleaned = re.sub(r"[\t\r\n]+", " ", value).strip()
    if cleaned and cleaned[0] in FORMULA_PREFIXES:
        cleaned = "'" + cleaned
    return cleaned


def append_entry(
    log_path: Path,
    *,
    action: str,
    why: str,
    evidence: str,
    next_step: str,
    timestamp: str | None = None,
) -> str:
    if not action.strip() or not why.strip() or not evidence.strip():
        raise ValueError("action, why, and evidence must be non-empty")
    raw_evidence = re.sub(r"[\t\r\n]+", " ", evidence).strip()
    if len(raw_evidence) > MAX_EVIDENCE_CHARS:
        raise ValueError(
            f"evidence must be a pointer (<= {MAX_EVIDENCE_CHARS} chars), not prose: got {len(raw_evidence)} chars"
        )

    ts = timestamp or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    row = "\t".join(
        [
            sanitize_cell(ts),
            sanitize_cell(action),
            sanitize_cell(why),
            sanitize_cell(evidence),
            sanitize_cell(next_step or "-"),
        ]
    ) + "\n"

    log_path.parent.mkdir(parents=True, exist_ok=True)
    needs_header = not log_path.exists() or log_path.stat().st_size == 0
    with log_path.open("a", encoding="utf-8", newline="") as fh:
        if needs_header:
            fh.write(HEADER)
        fh.write(row)
    return row


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Append a pointer-evidenced row to work-log.tsv.")
    parser.add_argument("--file", default=".l2ec/work-log.tsv", help="Target TSV path")
    parser.add_argument("--action", required=True, help="What happened or changed")
    parser.add_argument("--why", required=True, help="Reason or trigger")
    parser.add_argument("--evidence", required=True, help="Pointer only: SHA, file:line, screenshot, command+exit")
    parser.add_argument("--next", dest="next_step", default="-", help="Next step or follow-up")
    args = parser.parse_args(argv)

    try:
        row = append_entry(
            Path(args.file),
            action=args.action,
            why=args.why,
            evidence=args.evidence,
            next_step=args.next_step,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(row, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
