# <Project Name>

> <What this does and for whom>. Uses L2EC.

## Run & Verify

- Start: `<command>`
- Verify: `<one command for types, lint, tests and critical flows>`
- Pass: <expected result and manual checks>

## Engineering

- Let names, types and structure explain the code. Document only essential usage, hidden constraints and rationale. Skip comments that restate code.
- Prefer cohesive modules, narrow dependencies, guard clauses and linear flow. Pass dependencies explicitly. Resolve defaults at boundaries.
- Unit-test pure logic. Prefer real integrations. Justify test doubles. Never fake the behavior under test.
- Automate routine work with existing tools. Leave editable artifacts a fresh developer or agent can verify without the original chat.

## Self-Evident Design

- Show the action, consequence and result. Fix layout, controls or feedback before adding instructions.
- Cut redundant copy, filler cards and internal design notes. Keep warnings, recovery steps, accessible names and creative intent.
- Add agent access only for real tasks. Reuse logic and interfaces. Make results observable and mistakes recoverable.

## Resume & Delegate

- Start with applicable rules, the task and relevant code. Read specs by task, ADRs by decision and logs by failure or audit.
- Give workers their checkout, rules, scope, acceptance criteria and Verify command. Pass missing essentials inline. Return paths, results and gaps. Recheck merged work.
- Use project-doctor if available for risky changes or milestones. Retire completed work with permission. Archive only when history cannot meet a concrete need.

## Preferences

> Up to 10 lines of lasting choices. Drop any enforced by code or checks.

## Architecture Whys (ADR)

> Write 1–3 sentences in `.l2ec/adr/D<id>-<slug>.md` only for hard-to-reverse, surprising decisions with real trade-offs. Use increasing unique IDs, no status. Retire superseded ADRs with permission.
