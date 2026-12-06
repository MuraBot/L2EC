<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="L2EC" width="320">
  </picture>
</p>

<p align="center">
  <strong>An agent-native, low-prose project workflow.</strong><br>
  Code, types, and behavioral tests carry the truth. Keep prose strictly to active goals, persistent user preferences, and rare non-obvious Whys.
</p>

<p align="center">
  English · <a href="README.zh-CN.md">简体中文</a>
</p>

---

- **1 thin router** (`skills/l2ec/SKILL.md`) + **4 stage-isolated playbooks** + **11 lazy-loaded skills** (all marked `disable-model-invocation: true` with Codex `agents/openai.yaml` guards).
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

`bro`, `ketchup`, `prototype-arena`, `taste-gate`, `show-me-your-work`, `reflect`

**Composable** (install together for full workflow routing):

| Skill | Works with |
|---|---|
| `l2ec` | `grill`, `to-decision`, `to-spec`, `prototype-arena`, `taste-gate`, `correct`, `ketchup`, `bro`, `reflect`, `tune-mode`, `show-me-your-work` |
| `grill` | `to-decision`, `to-spec`, `prototype-arena` |
| `to-spec` | `to-decision` |
| `to-decision` / `correct` / `tune-mode` | `l2ec` |

## Repository Layout

```text
L2EC/
├── skills/
│   ├── l2ec/                 # Thin router + 4 stage-isolated playbooks
│   ├── grill/                # Built-in design-tree & frontier interview
│   ├── to-decision/          # Default temporary ticket + preference/ADR router
│   ├── to-spec/              # Formal specification exit
│   ├── prototype-arena/      # Throwaway logic/UI prototypes & multi-approach arena
│   ├── taste-gate/           # Delivery vs Craft scoring & candid counter-argument
│   ├── correct/              # 5-layer mistake ladder & unique-ID ADR governance
│   ├── ketchup/              # Sub-second snapshot via scripts/ketchup.py
│   ├── bro/                  # On-demand zero-jargon translator
│   ├── reflect/              # Post-task 6-month lesson filter & no-op pruner
│   ├── tune-mode/            # Capture recurring preferences into L2EC
│   └── show-me-your-work/    # Optional append-only TSV logger (scripts/log.py)
├── template/                 # Minimal 3-file project starter (AGENTS.md, CLAUDE.md, README.md)
├── evals/                    # Subtraction eval log
└── tests/                    # Behavior and structural integrity tests
```

## Quick Start

1. Copy `template/` into a new project folder (short ASCII name, no spaces) and run `git init -b main`.
2. Fill the one-line summary and initial preferences in `AGENTS.md`, then invoke `l2ec` to align the idea.
3. Run `/grill` for multi-branch designs, `/prototype-arena` when feel or state is unclear, and `/to-decision` to lock the temporary ticket.

## Verify L2EC

```powershell
python -m unittest discover -s tests -v
```

Requires Python 3 standard library only.

## License

[MIT](LICENSE)
