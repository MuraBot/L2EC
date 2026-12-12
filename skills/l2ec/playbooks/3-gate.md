# Playbook 3: Gate

Prove correctness with independent evidence, confirm craft through real user playtesting, then delete temporary artifacts so the repo stays prose-free.

## Gate 1: Independent Adversarial Review (Correctness)

Open a clean session without implementation history (prefer a different model family). Focus on end-to-end flow, module integration, and edge cases.

1. **Inspect artifacts, not narration**: Read only the active ticket, git diff, tests, and raw evidence (command outputs, screenshots). Skip the implementer's reasoning transcript.
2. **Run it yourself**: Execute verification commands and walk the user flow end-to-end. Check actual passing test counts; skipped tests or compile-only checks do not pass.
3. **Proven findings only + honest exit**: Report each defect as `location — defect — repro input/observation — fix`. If clean, return `"No flags"` plus what you verified; never invent findings to look thorough.
4. **Hard blockers**: Reject any change that invokes Claude API/CLI from non-Claude tooling, reads `~/.claude/` or credential paths, or weakens tests to pass.

For milestones, risky refactors or multi-worker merges, compare the integrated diff with project engineering rules.
If installed, read `../../project-doctor/SKILL.md` in report mode. Reuse a current scan of the same revision and scope. Check the affected modules first.
Confirm hotspots in source before requesting changes. A threshold alone never blocks delivery. If unavailable, use native checks and record the gap.

## Gate 2: Taste Gate (Craft)

After Gate 1 passes, run `../../taste-gate/SKILL.md` so the user tests the live artifact, gives Delivery & Craft scores, and reviews your strongest counter-argument and one creative pitch.

## Gate 3: Clean Exit

Once the user signs off:
1. **Close the temporary ticket**: If present, delete `.l2ec/current.md` (or close the issue). Delivered behaviors now live in code and tests.
2. **Prune preferences and ADRs**: Remove any `AGENTS.md` preference now enforced by code, types, lint, or tests. Delete obsolete ADRs.
3. **Clear throwaway artifacts**: Confirm no prototype files remain on `main` (keep them on throwaway branches only) and remove temporary render caches.
4. Offer `../../reflect/SKILL.md` if this cycle exposed a durable lesson or a dead rule in L2EC.

## Done Criterion

Zero unresolved severe review findings, user Taste Gate sign-off complete, temporary ticket removed, and test suite green.
