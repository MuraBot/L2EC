# <Project Name>

> One-sentence summary: what this project is and who uses it. Follows the L2EC workflow.

## Run & Verify

- Start: `<launch command>`
- Verify: `<single project command for type checks, lint, tests and critical flows>`
- Pass: <expected result and evidence, including any manual checks>

## Engineering

- Prefer linear control flow, guard clauses, cohesive modules, and narrow dependencies. Avoid unnecessary indirection.
- Resolve defaults at system boundaries. Pass behavioral dependencies and configuration explicitly.
- Prefer real integrations. Keep unit tests for pure logic. Use test doubles only at justified boundaries. Never fake the behavior under test.
- Keep one source for each rule or value. Enforce repeatable checks with types, lint or tests. Review complexity hotspots before splitting code.

## Resume & Delegate

- Before coding, read this checkout's AGENTS.md, applicable nested instructions and the active ticket or issue if present. For a small change, use the current request.
- Give each subagent or CLI worker its own checkout root, rule paths, task, allowed scope, acceptance criteria and Verify command. Include missing instructions inline if the worker cannot access them.
- Return changed paths, the command, outcome and unverified items. The lead reviews the diff and reruns verification on the integrated result.
- For risky refactors, multi-worker merges or milestones, use project-doctor if available. Confirm findings against source and project checks. Routine edits need only relevant checks.

## Preferences

> Record only persistent cross-round user preferences invisible in code, types, or lint (max 10 lines, 1 line each).
> Delete any line the moment architecture, types, lint, or tests enforce it automatically.

- (Example: Prefer mature off-the-shelf libraries over custom reimplementations.)

## Architecture Whys (ADR)

> Create `.l2ec/adr/D<id>-<slug>.md` (1–3 sentences, unique incrementing ID, no `Status`) only when all three hold: hard to reverse, surprising without context, and real trade-off. Delete superseded ADRs immediately.
