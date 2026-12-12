---
name: taste-gate
description: "L2EC's Taste Layer: evaluate shipped work against experience goals, collect Delivery Score vs Craft Score from the user, present the strongest counter-argument against the current direction, and pitch one creative upgrade. Triggers: \"品味把关\", \"试玩打分\", \"作品分\", \"taste gate\"."
disable-model-invocation: true
---

# Taste Gate

Automated tests prove the build is **correct**; Taste Gate ensures it is **genuinely good, usable, and joyful**.

## When to Run

- **Milestone start**: Define 3–5 felt experience goals (user feelings, not technical metrics).
- **Milestone / feature close**: Run immediately after automated verification passes.

## Protocol

1. **Hand over a live experience**: Share the build or screenshots. For interactive work, give a goal without steps. Can users predict the effect, finish and recognize success or recover from an error? Flag the first hesitation. Check whether copy helps the user decide or merely narrates the implementation. Fix confusing controls first. Verify interactions live.
2. **Collect dual scores (1–5 each + one-sentence gut reaction)**:
   - **Delivery Score**: Did it work accurately across requirements and edge cases?
   - **Craft Score**: Against the 3–5 experience goals, does it look, feel, and play great?
3. **Give two candid agent outputs (zero flattery)**:
   - **Strongest counter-argument**: If a fresh owner with zero sunk cost took over today, what is the strongest case against the current direction? State confidence (`high` / `medium` / `low`).
   - **One creative pitch**: Applying Experience First, propose one interaction, gameplay, or visual idea that meaningfully lifts the Craft Score. Label it optional for user approval.
4. **Pivot check**: If Craft Score ≤ 3 or a core premise failed, propose a first-principles redesign instead of incremental patching.
