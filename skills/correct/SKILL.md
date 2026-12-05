---
name: correct
description: "Find mistakes agents keep repeating in a repo and make each impossible at the highest level: architecture -> types -> lint -> behavioral test -> docs last. Proves each check fails on a real past mistake and maintains unique ADRs. Triggers: \"除根\", \"防错阶梯\", \"老犯同样的错\", \"correct\"."
disable-model-invocation: true
---

# Correct

Assume every future agent sees only the files it opens, copies the nearest pattern, and takes the shortest path that compiles. Reshape the repo so a locally obvious change is globally right.

## 1. Group Mistake Classes

Inspect recent commits, reverts, review notes, and workaround comments. A pattern becomes a mistake class once it occurs **twice**.

## 2. Fix at the Highest Level That Works

Apply strictly from top to bottom:
1. **Architecture**: Give every state one owner and every task one supported path. Delete legacy ways and dead code agents might copy.
2. **Types**: Make illegal states unrepresentable at compile time.
3. **Lint / Static check**: Write an error message that names the exact file, type, or function to use instead. If legacy violations exist, fail on newly added ones.
4. **Behavioral test**: Add a regression test at the public seam; delete tests that pass when behavior breaks or break on internal refactors.
5. **Docs (last resort)**: Only for judgment calls no higher layer can enforce. If an item meets all 3 ADR bars (hard to reverse, surprising without context, real trade-off), write a 1–3 sentence unique-ID ADR per `../l2ec/playbooks/4-correct.md` and delete any superseded ADR.

## 3. Prove Red & Retire Prose

1. **Prove the trap works**: Demonstrate every new lint or test fails **red** on a real past mistake, then turns **green** after the fix.
2. **Retire enforced rules**: Delete any `AGENTS.md` preference line once layers 1–4 enforce it.

## Reply Format

For each class: `evidence pointers` → `level chosen` → `why higher levels could not catch it` → `red/green proof` → `retired rules/ADRs deleted`.
