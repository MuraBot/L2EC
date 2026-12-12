# Playbook 3: Gate

Prove correctness with independent evidence, confirm craft through real user playtesting, then retire completed work with permission.

## Gate 1: Independent Adversarial Review (Correctness)

Open a clean session without implementation history (prefer a different model family). Focus on end-to-end flow, module integration, and edge cases.

1. **Inspect artifacts, not narration**: Check the active acceptance criteria (request, ticket or relevant spec sections), diff, tests and raw results. Skip implementation narration.
2. **Run it yourself**: Execute verification commands and walk the user flow end-to-end. Check actual passing test counts; skipped tests or compile-only checks do not pass.
3. **Proven findings only + honest exit**: Report each defect as `location — defect — repro input/observation — fix`. If clean, return `"No flags"` plus what you verified; never invent findings to look thorough.
4. **Hard blockers**: Reject any change that invokes Claude API/CLI from non-Claude tooling, reads `~/.claude/` or credential paths, or weakens tests to pass.

For milestones, risky refactors or multi-worker merges, compare the integrated diff with project engineering rules.
If installed, read `../../project-doctor/SKILL.md` in report mode. Reuse a current scan of the same revision and scope. Check the affected modules first.
Confirm hotspots in source before requesting changes. A threshold alone never blocks delivery. If unavailable, use native checks and record the gap.

## Gate 2: Taste Gate (Craft)

After Gate 1 passes, run `../../taste-gate/SKILL.md` so the user tests the live artifact, gives Delivery & Craft scores, and reviews your strongest counter-argument and one creative pitch.

## Gate 3: Clean Exit

After sign-off, obtain permission before deleting files or closing issues. Report pending cleanup if blocked.
Use existing tools for inventory, comparison and retention. For Git files, check tracking and compare against HEAD. Preserve untracked, ignored or changed material until reviewed. Archive only if required or if existing history cannot serve a concrete future use.
1. **Close completed work**: Retire the relevant issue, `.l2ec/current.md` or `.l2ec/spec.md` only when its entire scope ships. Keep shared or unfinished specs.
2. **Prune preferences and ADRs**: Remove any `AGENTS.md` preference now enforced by code, types, lint, or tests. Delete obsolete ADRs.
3. **Clear temporary artifacts**: Keep prototypes off `main`. Use project cleanup commands for disposable caches within the approved scope. For unattended runs, follow the log retention rule in `../../show-me-your-work/SKILL.md`.
4. Offer `../../reflect/SKILL.md` if this cycle exposed a durable lesson or a dead rule in L2EC.

## Done Criterion

Zero unresolved severe review findings, user Taste Gate sign-off complete, cleanup completed or pending items disclosed, and test suite green.
