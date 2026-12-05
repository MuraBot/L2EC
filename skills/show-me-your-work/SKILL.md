---
name: show-me-your-work
description: "Optional addon for long unattended runs: maintain an append-only TSV decision/evidence log with pointer-only evidence and require cross-model verification before shipping. Triggers: \"审计日志\", \"无人值守记录\", \"show me your work\"."
disable-model-invocation: true
---

# Show Me Your Work (Optional Addon)

Enable only for **long unattended runs (> 1 hour)**. Skip for normal short-to-medium tasks.

## Four Rules

1. **One append-only log**: Write to `.l2ec/work-log.tsv` (schema in `./references/work-log.tsv`) exclusively via `./scripts/log.py`. Never edit historical rows.
2. **Evidence is a pointer, not prose**: Fill `evidence` only with a commit SHA, `file:line`, command + exit code, or screenshot path. **Never a paragraph.**
3. **Correct the log, not the story**: Before handoff, check the real execution trace. If any log row contradicts what actually happened, append a new row superseding it—never rewrite history.
4. **Cross-model review**: Before shipping major unattended work, have a different model family audit `.l2ec/work-log.tsv` against the actual diff and screenshots. Self-review does not count.

## Usage

```powershell
python ./scripts/log.py `
  --file .l2ec/work-log.tsv `
  --action "reverted helper canvas layout" `
  --why "headless screenshot rendered blank" `
  --evidence "screenshots/check-01.png; exit=1" `
  --next "added non-empty canvas check to .l2ec/verify/run.py"
```

## Canonical Example

`2026-12-05T01:00:00Z	threw out blank screenshot render	checked real png instead of trusting exit 0	screenshots/m1.png	added pixel variance check to .l2ec/verify/run.py`
