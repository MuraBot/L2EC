<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="L2EC" width="320">
  </picture>
</p>

<p align="center">
  <strong>An agent-native, low-prose project workflow.</strong><br>
  Make products understandable without coaching, code readable without narration and results independently verifiable. A new contributor or coding agent should be able to resume from the checkout alone. Add automation interfaces only for demonstrated needs.
</p>

<p align="center">
  English · <a href="README.zh-CN.md">简体中文</a>
</p>

---

As models improve, retire rules and skills that no longer improve outcomes, even if that eventually leaves no need for L2EC.

- **1 thin router** (`skills/l2ec/SKILL.md`) + **4 stage-isolated playbooks** + **17 lazy-loaded skills** (all marked `disable-model-invocation: true` with Codex `agents/openai.yaml` guards).
- **Zero Markdown policing**: no prose linters or bloated spec trees. Invest automation in project-native verification (`.l2ec/verify/`) and co-located scripts (`ketchup.py`, `log.py`).
- **Built-in Taste Gate**: pair engineering correctness (**Delivery Score**) with real user feel and craft (**Craft Score**).

## Install

L2EC follows the open [Agent Skills](https://agentskills.io) layout (`skills/<name>/SKILL.md`), working across Claude Code, Codex, Cursor, Antigravity, and other compatible harnesses:

```bash
npx skills add MuraBot/L2EC
```

You can also clone the repo and copy individual folders from `skills/` directly into your harness's skill directory.

## Skills

**Standalone** (each works completely on its own):

`reframe`, `sharpen`, `insane`, `how`, `unslop`, `bro`, `ketchup`, `prototype-arena`, `taste-gate`, `project-doctor`, `show-me-your-work`, `reflect`

**Composable** (install together for full workflow routing):

| Skill | Works with |
|---|---|
| `l2ec` | `reframe`, `sharpen`, `insane`, `grill`, `to-decision`, `to-spec`, `prototype-arena`, `taste-gate`, `correct`, `how`, `ketchup`, `bro`, `unslop`, `reflect`, `tune-mode`, `show-me-your-work`, `project-doctor` |
| `grill` | `to-decision`, `to-spec`, `prototype-arena` |
| `to-spec` | `to-decision` |
| `to-decision` / `correct` / `tune-mode` | `l2ec` |

## Repository Layout

```text
L2EC/
├── skills/
│   ├── l2ec/                 # Thin router + 4 stage-isolated playbooks
│   ├── reframe/              # Disambiguate problem, research expert terms & neighboring fields
│   ├── sharpen/              # 4 expert-depth questions + experiment-vs-preference prompt rewrite
│   ├── insane/               # Guarded breakthrough-forcing prompt rewriter (engineering & creative)
│   ├── grill/                # Built-in design-tree & frontier interview
│   ├── to-decision/          # Default temporary ticket, preference cap & unique-ID ADRs
│   ├── to-spec/              # Formal specification exit
│   ├── prototype-arena/      # Throwaway logic/UI prototypes & multi-approach arena
│   ├── taste-gate/           # Delivery vs Craft scoring & candid counter-argument
│   ├── correct/              # 5-layer mistake ladder & red-proof regression checks
│   ├── how/                  # Read-only subagent architecture walkthrough
│   ├── ketchup/              # Local snapshot via scripts/ketchup.py
│   ├── bro/                  # On-demand zero-jargon translator
│   ├── unslop/               # Stable-ID rules that cut AI tells from writing
│   ├── reflect/              # Post-task 6-month lesson filter & no-op pruner
│   ├── tune-mode/            # Capture recurring preferences into L2EC
│   ├── project-doctor/       # Standalone repository health scan and handoff
│   └── show-me-your-work/    # Optional append-only TSV logger (scripts/log.py)
├── template/                 # Minimal 3-file project starter (AGENTS.md, CLAUDE.md, README.md)
├── evals/                    # Subtraction eval log
└── tests/                    # Behavior and structural integrity tests
```

## Quick Start

1. Align goals and acceptance criteria with `l2ec`. After approval, Build guides the agent through seeding project rules from the bundled starter. For manual setup copy `template/`.
2. Preserve existing choices and fill in verified commands. Resume from the checkout's `AGENTS.md` and active task. Pass rules, scope, acceptance criteria and commands to every worker.
3. Keep engineering principles in the checkout. Load detailed checks for takeovers, risky refactors, merges or milestones. Verify delivery with native types, lint, tests and user journeys.

Use `grill` for branching decisions, `prototype-arena` to compare interactions and `to-decision` to capture the active ticket.

## Standalone project-doctor

Copy just `skills/project-doctor/`. The scanner needs Python 3.9+ and its standard library. Git metrics require Git. The agent defaults to read-only `report`, writes a task list in `handoff`, and edits only within authorization in `fix`. From the skill directory run:

```sh
python scripts/scan_health.py "path/to/repo"
python scripts/scan_health.py "path/to/repo" --scope src --format json
python scripts/scan_health.py "path/to/repo" --churn-days 60
```

## Verify L2EC

```powershell
python -m unittest discover -s tests -v
```

Requires Python 3 standard library only.

## Credits & Inspirations

L2EC stands on the shoulders of two open-source agent skill collections and adapts their strongest ideas into a single lean workflow:

- **[pstack](https://github.com/cursor/plugins/tree/main/pstack)** by Lauren Tan (`@poteto`) — standalone mirror [backnotprop/pstack](https://github.com/backnotprop/pstack) (with `bro` originally created by [backnotprop/bro](https://github.com/backnotprop/bro)):
  - Lazy-loaded `skills/<name>/SKILL.md` layout (`disable-model-invocation: true` + Codex `agents/openai.yaml` guards), *"No is an acceptable answer"*, and concise imperative prompt craft.
  - Skills and ideas adapted: `reframe`, `sharpen`, `how`, `unslop`, `correct` (5-layer mistake ladder + red-proof rule), `ketchup`, `bro`, `reflect` (6-month filter + approval gate), `tune-mode` (adapted from `automate-me`), `show-me-your-work` (append-only TSV + pointer-only evidence), `arena`, `in-your-own-words` (folded into `1-align`), project-native verification (`.l2ec/verify/`), and core engineering principles (*Attack the Premise*, *Subtract Before You Add*, *Laziness Protocol*, *Type System Discipline*, *Test Behavior Not Implementation*, *Guard the Context Window*, *Build the Lever*, *Experience First*, *Redesign from First Principles*).
- **[mattpocock/skills](https://github.com/mattpocock/skills)** by Matt Pocock (`@mattpocockuk`):
  - Skills and ideas adapted: `grill` (design-tree & frontier interview with background fact lookups, from `grill-me` / `grilling`), `to-spec` (highest/fewest test seams, no brittle file paths, prototype-validated snippet exception, temporary ticket lifecycle), dual-branch throwaway prototypes & throwaway-branch capture (from `prototype`), 3-bar unique-ID ADRs with direct deletion and no `Status` field (from `domain-modeling` / `ADR-FORMAT.md`), and skill-writing principles from `writing-for-agents` (sequence splitting against premature completion, leading words, no-op pruning).
- **L2EC additions**: unified thin router + 4 stage-isolated playbooks to minimize tool-call overhead, `insane` (inspired by `@poteto`'s *"delusional prompting"*: engineering & creative breakthrough prompt rewriter with intent invariants, domain-peak benchmarks, guardrail counter-metrics, and empirical proof), `to-decision` (lifespan routing across temporary tickets, capped `AGENTS.md` preferences, and unique-ID ADRs), local `scripts/ketchup.py`, and **Taste Gate** (`taste-gate`: Experience Goals + Delivery Score vs Craft Score + candid counter-argument).

## License

[MIT](LICENSE)
