# Playbook 2: Build

Turn the active ticket into working code, strict types, and an executable verification loop.

## Before Coding

1. Read checkout rules and the active request, issue or `.l2ec/current.md`. For formal work, open only relevant sections of `.l2ec/spec.md`. Check remaining criteria against the diff.
2. On approved project setup, seed a missing project `AGENTS.md` from `../assets/AGENTS.md`. Fill in the summary and real commands. For existing projects merge only missing, compatible guidance once. For Claude projects with no existing bridge, add `@AGENTS.md` to a new `CLAUDE.md`. Preserve local choices, never replace existing files or copy personal rules. For a one-off fix, follow the guidance in memory without scaffolding. Include it in any worker brief.
3. Use project rules first. Consult the starter only for missing guidance, including **Self-Evident Design** for user-facing work. Replace unknown commands with tested ones as the first slice lands. Keep the handoff usable without installed skills.

## Delegation

Follow **Resume & Delegate** in the project or the bundled template. Send this block with every coding assignment, including nested delegation:

```text
Checkout / cwd: <worker's actual root>
Read first: <AGENTS.md and applicable local instructions or inline rules>
Before edits: confirm checkout, scope, rules and Verify command. Stop on mismatch.
Task and allowed paths: <ticket or inline scope and exclusions>
Accept when: <observable result>
Verify: <command and expected outcome>
Return: <changed paths, results, gaps, pointers to failures. Omit transcripts.>
```

Start the CLI in that checkout. Check that the worker can access the rules and ticket there. Supply their relevant text if missing or uncommitted. Stop if the checkout or scope is wrong. Resolve conflicting instructions before edits. Review the returned diff and independently run the integrated checks.

## Execution Loop

1. **Build the verification lever first**: For a new project without an existing verification command, create `.l2ec/verify/` on the first thin end-to-end slice (launch, exercise key CLI/UI behavior, non-zero exit on failure, capture screenshots for visual apps) and register its single run command in `AGENTS.md`.
2. **Code as spec**: Define real language types, schemas, and state machines first so illegal states fail compilation. Keep comments that explain non-obvious constraints. Cut restatements.
3. **Ship vertical slices**: Build one verifiable slice at a time through the agreed public seam. Test external user-visible behavior, never internal wiring. Verify and commit each slice. At handoff, refresh the active task with remaining checks and evidence pointers. Reuse the task instead of adding a handoff document.
4. **Attack the premise**: Stuck twice under the same premise → stop, state the premise, run a minimal experiment on the premise itself. Escalate to the user only if the premise breaks or scope must change.
5. **Keep verification in sync**: Whenever core entry points, commands, or UI flows change, update `.l2ec/verify/` in the same change.
6. **Long unattended runs**: Only when running unattended for > 1 hour, attach `../../show-me-your-work/SKILL.md`.

## Done Criterion

Every automatable acceptance criterion passes in `.l2ec/verify/` (or the test/lint suite) with pointer evidence: commit SHA, exit code, passing test count, and screenshot paths when visual.
