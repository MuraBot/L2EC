---
name: grill
description: "Relentless design-tree interview to clear every unstated assumption before writing specs or code. Triggers: \"追问\", \"压测想法\", \"grill me\"."
disable-model-invocation: true
---

# Grill

Interview the user relentlessly until you reach shared understanding across the entire **design tree**. Stateless: write no production code and do not rush into ticket output while grilling.

## Protocol

1. Map the design as a **dependency tree**: each decision branches into downstream decisions that depend on it.
2. Work in **rounds** along the **frontier** (every decision whose prerequisites are already settled). Ask the whole frontier in one round, then wait for answers before recomputing the next frontier. Hold downstream questions for later rounds.
3. **Facts belong to the agent; decisions belong to the user**: Dispatch a background subagent for any fact lookup in the repo, environment, or docs. Never block the round on it—only questions downstream of that fact wait; ask the rest of the frontier now.
4. Number every question, state concrete options and your recommendation, and phrase it so "yes" accepts your recommendation.

## Round Format

```text
❓ Q1 - <Title>: <Question and options>
➡️ Recommendation: <Recommended choice + one-sentence reason>

---

❓ Q2 - <Title>: <Question and options>
➡️ Recommendation: <Recommended choice + one-sentence reason>
```

## Done Criterion

The frontier is empty with zero silent assumptions, and the user confirms shared understanding. Let the user choose the next exit: `../to-decision/SKILL.md`, `../to-spec/SKILL.md`, or `../prototype-arena/SKILL.md`.
