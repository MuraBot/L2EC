---
name: reframe
description: "Teach the expert vocabulary for what the user is building, borrow terms from neighboring fields that solved the same problem shape, verify primary citations, then rewrite their description with those terms. Triggers: \"翻译成内行词\", \"专业术语重述\", \"reframe\"."
disable-model-invocation: true
---

# Reframe

Teach the user the expert vocabulary for what they are building. Start from their actual files, code, and description—never a digested summary.

If the description fits more than one problem, first list the 2–3 problems it could be, each with its canonical term and the distinguishing sign. Then teach the most likely one and state why you picked it.

## Steps

1. **8–12 expert terms** ranked by how much each changes what gets built. For each term give:
   - The term and its meaning in one plain sentence.
   - Which part of the user's description it names.
   - One real project, paper, or system that uses it that way, with a link.
   - What that term lets the user ask an agent for.
2. **2–3 neighboring fields** that solved the same problem shape under other names. For each, state what carries over, where the analogy breaks, and which terms transfer back.
3. **Blind spots**: Name what the user did not mention but should care about.
4. **Rewrite**: Rewrite the user's description using the new terms.

## Verification Rule

Open every cited link and confirm it uses the term that way. Cut any citation you cannot confirm. No padding.
