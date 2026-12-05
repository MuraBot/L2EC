---
name: tune-mode
description: "Capture or refresh the user's recurring collaboration preferences, favorite prompts, and workflow pace into L2EC through concise multi-choice confirmation and a human vibe-check. Triggers: \"固定我的偏好\", \"记住推进方式\", \"定制 L2EC\", \"tune-mode\"."
disable-model-invocation: true
---

# Tune Mode

Extract the user's recurring preferences, favorite prompt patterns, and workflow pace into L2EC (or refresh existing entries).

## Scope & Safety

- Mine only the **current conversation** plus prompt or note samples the user explicitly shares. Never scan `~/.claude/`, AppData Claude directories, or credential files.

## Steps

1. **Read current state first**: Read `../l2ec/SKILL.md` and target files to avoid duplicate rules.
2. **Extract high-confidence signals**: Look for response cadence, autonomy boundaries, alignment/prototype habits, verification posture, and favorite commands. **Drop lone signals; keep patterns seen 2+ times or explicitly locked by the user.**
3. **Run 1–2 short multi-choice rounds**: Use numbered choices (3–5 options each, with recommendations) to fill uncovered workflow preferences, plus one open catch-all question. Never dump a long questionnaire.
4. **Draft edits under 4 guardrails**:
   - **Non-default rules only**: Cut fluff like "communicate clearly"; state concrete behaviors (e.g., "use tables for option trade-offs").
   - **Never force symmetry**: Skip any section that has no real custom rule.
   - **Reference, never copy**: Point to existing skills by path instead of pasting their bodies.
   - **Generic naming & zero slop**: Use `"the user"` (never hardcode personal names); cut any sentence that could appear unchanged in another project's docs.
5. **Vibe-check before landing**: Show the exact diff for the user to judge ("Does this match how you actually work? Anything missing or bloated?"), then write only after approval.
