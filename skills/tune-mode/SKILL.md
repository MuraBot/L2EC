---
name: tune-mode
description: "Capture or refresh the user's recurring collaboration preferences, favorite prompts, and workflow pace into L2EC itself through concise multi-choice confirmation and a human vibe-check."
disable-model-invocation: true
---

# Tune Mode（提取偏好并固化推进方式到 L2EC 本体）

把用户稳定的个人偏好、顺手的提示词套路与喜欢的推进节奏，提炼并固化进 L2EC 本体（或同步刷新已有配置）。

## 边界与安全

- 只基于**当前对话**以及用户主动提供的提示词/笔记样本提炼，**严禁跨目录扫描 `~/.claude/`、AppData Claude 目录或任何凭据文件**。

## 流程

1. **先读现状**：读取 `<L2EC_ROOT>/SKILL.md` 及目标待改文件，避免重复写入已有规则。
2. **搜集高置信信号**：从本轮对话或用户给出的提示词中提取偏好，聚焦：回复节奏与格式、自主边界、对齐与原型习惯、验收姿态、常用口令。**孤例默认丢弃，重复出现 2 次以上或用户明确拍板的才保留。**
3. **1~2 轮轻量多选补全**：用编号多选（每题 3~5 个选项，附推荐）补齐没聊到的推进偏好，最后加 1 个开放题兜底；绝不一次抛出一长串问题。
4. **按 4 条护栏起草改动 diff**：
   - **只写非默认行为**：删掉“清晰沟通”这类空话，只写具体可判定规则（例如「对比方案用表格，并列项才用列表」）。
   - **不强求对称**：没有专门规则的维度直接留空不建节。
   - **只引用不抄录**：已有技能只写路径引用，不复制粘贴内容。
   - **通用称谓与去 AI 味**：正文一律写「用户 / the user」，不硬编码个人名字；删掉「原封不动贴到别的项目也成立」的泛泛套话。
5. **Vibe-check 后落盘**：把精确改动展示给用户凭直觉验收（「读起来像不像你平时的节奏？有没有漏掉或写多余的？」），确认后再修改文件。
