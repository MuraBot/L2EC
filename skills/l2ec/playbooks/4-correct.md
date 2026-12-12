# Playbook 4: Correct

Eliminate recurring defects at the highest enforceable level and retire redundant preference lines.

## 1. Reproduce & Test the Premise

1. Build a tight loop that goes **red** on the bug before editing production code.
2. Failed twice under the same premise → stop, write down the premise, and test it directly. Never layer a third workaround.
3. If the underlying premise is broken, propose a first-principles redesign instead of stacking compatibility shims.

## 2. Enforce at the Highest Level

Run `../../correct/SKILL.md` in strict descending priority:
1. **Architecture** — single owner per state, one supported path, delete dead ways an agent might copy.
2. **Types** — make illegal states unrepresentable at compile time.
3. **Lint / Static check** — error message names the exact file, type, or function to use instead.
4. **Behavioral test** — add a regression test and prove it fails on the original bug.
5. **Docs (last resort)** — only for judgment calls no higher layer can catch; route qualifying ADRs via `../../to-decision/SKILL.md`.

## 3. Retire Obsolete Preferences

After any layer 1–4 fix, delete every `AGENTS.md` `## Preferences` line now enforced automatically.

## Done Criterion

New check proven red on the past mistake and green after the fix; redundant rules pruned, superseded ADRs retired with permission or flagged for cleanup.
