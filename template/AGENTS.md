# <Project Name>

> One-sentence summary: what this project is and who uses it. Follows the L2EC workflow.

## Run & Verify

- Start: `<launch command>`
- Verify: `<single command running tests, lint, and .l2ec/verify/>`

## Preferences

> Record only persistent cross-round user preferences invisible in code, types, or lint (max 10 lines, 1 line each).
> Delete any line the moment architecture, types, lint, or tests enforce it automatically.

- (Example: Prefer mature off-the-shelf libraries over custom reimplementations.)

## Architecture Whys (ADR)

> Create `.l2ec/adr/D001-slug.md` (1–3 sentences, unique incrementing ID, no `Status`) only when all three hold: hard to reverse, surprising without context, and real trade-off. Delete superseded ADRs immediately.
