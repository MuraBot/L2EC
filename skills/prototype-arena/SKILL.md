---
name: prototype-arena
description: "Build fast throwaway prototypes (single-HTML logic demo or toggleable UI variants) or run a multi-approach arena to settle design and feel questions with runnable code instead of prose debate. Triggers: \"跑原型\", \"原型对比\", \"赛马\", \"prototype\", \"arena\"."
disable-model-invocation: true
---

# Prototype & Arena

A prototype is **throwaway code built to answer one design question**. Run real code instead of debating feel in prose.

## 1. Pick the Branch

- **Logic / state model** ("Does this state transition or math feel right?"): Build one double-clickable HTML file or single-command script that prints the **full relevant state** after every action.
- **UI / interaction feel** ("What should this look and feel like?"): Build **2–3 radically different variants** behind a single toggle bar on an existing route or standalone preview.
- **Arena** (unprecedented design trade-off): Build 2–3 independent candidates in parallel, let the user test and pick the winning base, then graft standout strengths from the runners-up.

## 2. Speed Rules

1. **Throwaway from day one**: Label clearly as prototype/spike. Skip production tests, persistence (keep state in memory or a marked scratch file), and polish.
2. **One command to run**: Provide a single launch command or double-click path with zero setup friction.

## 3. Capture & Clean `main`

1. Once the user decides, fold validated decisions (and any trimmed type/state snippet) into the active ticket and production code.
2. Commit the prototype to a **throwaway branch** (e.g., `spike/<topic>`) as a primary source pointer, and remove prototype files from `main` so future agents never copy throwaway code.
