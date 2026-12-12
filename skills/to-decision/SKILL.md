---
name: to-decision
description: "Synthesize an aligned conversation into L2EC's default lightweight temporary ticket (.l2ec/current.md) and route persistent user preferences or qualifying ADRs to their single source of truth. Do not interview; just synthesize. Triggers: \"出决策单\", \"定当期目标\", \"to-decision\"."
disable-model-invocation: true
---

# To Decision (Default L2EC Exit)

Synthesize already-settled alignment, grilling, or prototype outcomes into an actionable ticket and route each item by lifespan. Do not re-interview the user.

## 1. Confirm the Test Seam First

Propose the **highest, fewest public seams** for testing the feature (prefer existing seams; ideal count is 1). Get a brief confirmation from the user before writing files.

## 2. Route by Lifespan (Single Source of Truth)

### A. Active Temporary Ticket → `.l2ec/current.md` (or issue)
With permission, delete/close once automated verification turns green and the user passes playtesting. Include only these 5 parts; omit brittle file paths and implementation prose (sole exception: inline a prototype-validated state machine, schema, or type shape trimmed to the decision core, marked as from prototype):

```markdown
# <One-sentence deliverable goal>

## Experience Goals (for Craft Score)
- <Felt user outcome 1>
- <Felt user outcome 2>

## Decisions Locked This Round
- <Chosen option / rejected option / prototype-validated type or state shape>

## Test Seam & Acceptance Checklist
- Seam: <Highest single/minimal public entry point>
- [ ] <Observable user behavior 1> — Verify: <command or user playtest>
- [ ] <Observable user behavior 2> — Verify: <command or user playtest>

## Out of Scope
- <Explicitly excluded work>
```

### B. New Persistent User Preferences → `AGENTS.md` (`## Preferences`)
Record only cross-round tastes or boundaries invisible in code/types/lint (hard cap 10 lines, 1 positive imperative line each; replace conflicting lines, and evict or promote to lint/tests before adding). Never copy workspace-root `AGENTS.md` rules into project files.

### C. Qualifying Architectural Whys → `.l2ec/adr/D001-slug.md` (Rare)
Only when all 3 hold (**hard to reverse**, **surprising without context**, **real trade-off**), lazily write 1–3 sentences (no `Status` field) at `.l2ec/adr/D<next>-slug.md`, where `next = max(existing files, git log history) + 1` (never reuse deleted IDs; leave gaps). When superseded, note the dropped option in the new ADR and retire the old file with permission.

## Done Criterion

Report exact files written, updated, or deleted, then pass the checkout root, applicable rules, ticket and verification command to `../l2ec/playbooks/2-build.md`.
