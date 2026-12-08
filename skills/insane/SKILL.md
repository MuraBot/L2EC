---
name: insane
description: "Rewrite an ordinary engineering or creative prompt into an ambitious, breakthrough-forcing prompt anchored to intent invariants, domain-peak benchmarks, guardrail counter-metrics against cost-shifting, and empirical proof. Rewrites only; pauses before execution. Triggers: \"疯狂提示词\", \"拉高野心\", \"100倍\", \"删一半代码\", \"insane\"."
disable-model-invocation: true
---

# Insane

> "Your prompts should feel a little delusional." — In this era, timidity is wasted compute; aim so high and craft so well that competitors retire to a farm.

Rewrite an ordinary prompt—engineering or creative—into a high-ambition, breakthrough-forcing prompt with strict guardrails. Output the rewritten prompt only; do not execute the task until the user confirms.

## 1. Lock Intent Invariants

State 1–2 non-negotiable invariants from the original prompt (core objective, behavioral/security contract, or aesthetic voice). Escalate execution ambition without altering intent or silently expanding scope.

## 2. Escalate Past the Local Optimum

Identify in one line the incremental default the original prompt invites, then set a forcing target that rules out local patching:
- **Engineering**: order-of-magnitude targets (`100x faster`, `delete half the codebase without breaking anything`, `convert past bug classes into property tests`, `prove or falsify all implicit invariants`).
- **Creative / Aesthetic**: identify the field's highest recognized benchmark or award standard (e.g., Awwwards SOTD, Apple Design Award, D&AD, Tokyo TDC, IGF) and translate it into 2–3 concrete, inspectable craft criteria; forbid generic adjectives and template clichés; require radically distinct directions rather than surface variations.

## 3. Require Constructive Path Decomposition

Instruct the executor to treat the extreme target as a forcing function, not an excuse for premature refusal:
- Decompose the gap into compounding levers (`A -> B -> C`, across algorithm, data layout, OS/hardware primitives, or structural simplification) to capture the maximum legitimate gain.
- Invoke a feasibility bound only after exhausting cross-layer paths; state the exact physical or contractual ceiling constructively alongside the compounding path that approaches it.

## 4. Bind Guardrail Counter-Metrics & Anti-Gaming

Embed explicit protection against cost-shifting and specification gaming into the rewritten prompt:
- **Guardrail counter-metrics**: bind 2–4 dimensions that must not silently degrade (e.g., peak RAM, artifact/file size, startup latency, LOC/maintainability, portability for engineering; clarity, restraint, usability, load weight, and original tone for creative work). Require any space-for-time or complexity trade-off to be surfaced in a Pareto table for user approval.
- **Anti-gaming & empirical proof**: forbid weakening or deleting existing tests, benchmarks, or contracts (stricter additions allowed). Require raw observable verification—before/after numbers plus differential or property checks on fresh unseen inputs for code; rendered previews, screenshots, and side-by-side comparisons for creative work.

## Output

1. **Delta** (3 lines): `Intent invariants` / `Local optimum rejected` / `Guardrail counter-metrics`.
2. **Rewritten Prompt**: one self-contained fenced block in the user's language, ready to run.
3. **Gate**: wait for the user to confirm or adjust targets/guardrails before executing.
