---
name: ketchup
description: "Catch the user up quickly after time away: runs deterministic scripts/ketchup.py for a concise local snapshot, then delivers a plain-language summary with screenshots and decisions waiting on them. Triggers: \"补课\", \"现在进度\", \"刚才干了什么\", \"ketchup\"."
disable-model-invocation: true
---

# Ketchup

Bring the user back up to speed without spending tokens exploring the repo blindly.

## Steps

1. **Run the deterministic collector first** from the project root using `./scripts/ketchup.py`:
   ```powershell
   python ./scripts/ketchup.py --root .
   ```
   Start with counts and up to five ADR names. Use `--details` only for per-file diff stats or the full ADR list. No spec, ADR or audit log bodies.
2. **Targeted fill only**: Read 1–2 specific files only if the snapshot leaves a critical question unclear.
3. **Deliver a 3-part plain-language brief**:
   - **What happened**: 3–5 plain bullets with commit SHAs or screenshot paths (no jargon walls).
   - **Blockers / risks**: One sentence on current friction, or `"All clear"`.
   - **Decisions waiting on you**: Numbered choices with options and your recommendation, or `"None"`.
