---
name: to-spec
description: "Synthesize an aligned conversation into a formal, detailed specification for external review, multi-milestone scoping, or issue-tracker publishing. Do not interview; just synthesize."
disable-model-invocation: true
---

# To Spec（正式细化规格出口）

仅在需要写细供他人评审、跨多里程碑拆大活、或发布到 GitHub Issue 时使用；日常个人迭代优先用 `skills/to-decision/SKILL.md`。**本阶段不再追问，只提炼已知共识。**

## 流程

1. 必要时快速查看现有代码，沿用代码里已有的领域词汇。
2. 先提出验收所用的**最高且最少的公开测试接缝（Seam）**（理想数量为 1 个），确认符合用户预期。
3. 按下方模板产出规格，发布到指定 Issue Tracker 或临时写入 `.l2ec/spec.md`（交付完毕即关闭/归档，不长期滞留主干）。

## 规格模板

```markdown
## 问题与目标
从用户视角说清要解决的问题与期望结果。

## 体验目标
- 3~5 条用户使用时的真实感受。

## 用户可观察行为清单
按编号列出覆盖完整场景的外部行为（一句一条，只写用户可见结果，不套八股长句）：
1. ...
2. ...

## 关键实现决策
仅记录已拍板的边界、接口契约与架构取舍。
严禁写具体文件路径与易过时的代码片段；唯一例外是原型已验证过的精简状态机、Schema 或类型形状（标明来自原型）。

## 测试接缝与验收决策
- 最高测试接缝：<入口>
- 仅测外部行为而非内部实现；列出需覆盖的关键边界与参考范例。

## Out of Scope
明确本规格不包含的范围。
```

若本轮同时敲定了长期用户偏好或满足 3 条门槛的 ADR，仍按 `skills/to-decision/SKILL.md` 的分流规则同步落到唯一持久位。
