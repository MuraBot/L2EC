---
name: sharpen
description: "Make a task deeper, not bigger, using four expert-depth questions, then rewrite the prompt so experiments settle testable choices while humans keep preference calls. Triggers: \"加深任务\", \"打磨需求\", \"专业度拉满\", \"sharpen\"."
disable-model-invocation: true
---

# Sharpen

Produce a **deeper** version of the task, not a bigger one. Before rewriting the prompt, answer four questions:

1. **Expert gap**: What would a top professional in this field do here that the user is not asking for? (Flag any scope-expanding extras as optional candidates rather than silently expanding scope.)
2. **Rawest source**: What primary source or rawest artifact would they start from instead of digested summaries?
3. **Methods & tools**: Which specific methods and tools would they use?
4. **External proof**: What, other than you or the user, proves the result is right?

## Rewrite the Prompt

Rewrite the user's prompt to ask for exactly those four outcomes.

Have the rewritten prompt instruct the agent to prototype any choice an experiment can settle and recommend an option from what it observed. Leave product or preference choices that no experiment can settle for the user to decide.
