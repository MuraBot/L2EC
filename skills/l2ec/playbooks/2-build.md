# Playbook 2: Build

Turn the active ticket into working code, strict types, and an executable verification loop.

## Before Coding

1. Read the active temporary ticket (`.l2ec/current.md` or issue) and `AGENTS.md`.
2. Check whether project verification exists under `.l2ec/verify/` or `AGENTS.md` (`Run & Verify`).

## Execution Loop

1. **Build the verification lever first**: If missing, create `.l2ec/verify/` on the first thin end-to-end slice (launch, exercise key CLI/UI behavior, non-zero exit on failure, capture screenshots for visual apps) and register its single run command in `AGENTS.md`.
2. **Code as spec**: Define real language types, schemas, and state machines first so illegal states fail compilation. Remove boilerplate and comments that restate code.
3. **Ship vertical slices**: Build one verifiable slice at a time through the agreed public seam. Test external user-visible behavior, never internal wiring. Run verification and commit per slice; start a fresh session when switching slices.
4. **Attack the premise**: Stuck twice under the same premise → stop, state the premise, run a minimal experiment on the premise itself. Escalate to the user only if the premise breaks or scope must change.
5. **Keep verification in sync**: Whenever core entry points, commands, or UI flows change, update `.l2ec/verify/` in the same change.
6. **Long unattended runs**: Only when running unattended for > 1 hour, attach `../../show-me-your-work/SKILL.md`.

## Done Criterion

Every automatable item in the active ticket passes in `.l2ec/verify/` (or the test/lint suite) with pointer evidence: commit SHA, exit code, passing test count, and screenshot paths when visual.
