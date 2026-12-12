---
name: to-spec
description: "Synthesize an aligned conversation into a formal specification for external review, multi-milestone planning, or an issue tracker. Do not interview; just synthesize. Triggers: \"写正式 spec\", \"输出规格\", \"to-spec\"."
disable-model-invocation: true
---

# To Spec (Formal Exit)

Use only when a detailed specification is needed for external review, multi-milestone scoping, or issue-tracker publishing. Default to `../to-decision/SKILL.md` for solo iterative work. Do not re-interview.

## Steps

1. Inspect existing code if needed; reuse canonical domain terms already in the codebase.
2. Propose the **highest, fewest public test seams** (ideal count is 1) and confirm with the user.
3. Publish the spec using the template below to the issue tracker or temporarily to `.l2ec/spec.md` (close/remove after shipping so prose does not sediment in the repo).

## Template

```markdown
## Problem & Goal
Describe the user problem and target outcome from the user's perspective.

## Experience Goals
- 3–5 concrete felt user-experience goals.

## Observable User Behaviors
Numbered list of external user-visible behaviors (one concise sentence each, no boilerplate):
1. ...
2. ...

## Key Implementation Decisions
Record settled boundaries, interface contracts, and architectural trade-offs only.
Omit file paths and code snippets; sole exception is a trimmed, prototype-validated state machine, schema, or type shape (noted as from prototype).

## Test Seam & Verification Decisions
- Highest seam: <entry point>
- Test external behavior only; list key edge cases and prior art tests to match.

## Out of Scope
Explicit exclusions for this spec.
```

Route any newly settled persistent preferences or qualifying ADRs using `../to-decision/SKILL.md`. When implementation is approved, start with **Before Coding** in `../l2ec/playbooks/2-build.md`.
