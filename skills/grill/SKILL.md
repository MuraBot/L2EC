---
name: grill
description: "Relentless design-tree interview to clear every unresolved assumption before writing specs or code. Use when a feature or architecture has multiple branches and hidden trade-offs."
disable-model-invocation: true
---

# Grill

反复追问直到你和用户对整棵**设计树（design tree）**达成共识。本技能无状态：追问期间不写正式代码，也不急于输出最终工单。

## 推进方式

1. 把待解决的问题画成一棵**设计树**：每个决定向下分出依赖它的子决定。
2. 按**轮次（rounds）**推进前沿层（**frontier**）：每轮只问「所有前置依赖都已敲定、无需靠猜就能问」的全部问题，一口气列完，等用户回复后再重算下一轮前沿。依赖本轮未决答案的问题留在下一轮。
3. **查事实是 Agent 的活，做决定才是用户的活**：能从代码库、环境或官方文档查到的事实，派子 Agent 在后台查，绝不问用户。后台查询不阻塞本轮——仅让依赖该事实的下游问题等待，其余前沿立刻发问。
4. 每道题编号、给清晰选项与你的推荐答案，措辞让答「是」等于接受推荐。

## 提问格式

```text
❓ Q1 - <问题标题>：<问题描述与可选方案>
➡️ 推荐：<你的推荐答案与一句理由>

---

❓ Q2 - <问题标题>：<问题描述与可选方案>
➡️ 推荐：<你的推荐答案与一句理由>
```

## 结束条件

设计树前沿彻底清空、没有任何静默假设，且用户明确确认达成共识后结束；随后由用户决定调用 `skills/to-decision/SKILL.md`、`skills/to-spec/SKILL.md` 或 `skills/prototype-arena/SKILL.md`。
