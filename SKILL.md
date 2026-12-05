---
name: l2ec
description: "Agent-native project workflow: fast alignment, built-in grilling, throwaway prototypes, decision-driven temporary tickets, project verification, Taste Gate, and Fusion-aware execution. Use when starting a project, aligning fuzzy requirements, building iteratively with executable verification, or working in a repo initialized from L2EC."
---

# L2EC

核心信条：代码、类型和行为测试说话；代码库不养长期散文。优先级：**正确性 > 用户的注意力 > token**。

## 零仪式直通线（小活免走全流程）

一句话说清、预计 30 分钟内能改完的小改动：跳过 `grill`、临时工单与 ADR，直接执行——
1. 1 句大白话复述你要改的现象。
2. 最小 diff 改代码与行为测试。
3. 跑项目验收命令并附原始指针证据（命令、退出码、测试数或截图路径）。

## 五条硬钢钉（全流程常驻）

1. **防错阶梯**：反复出错按 **架构 → 类型 → lint → 测试 → 文档** 消除；能靠前四层卡死就删文字。
2. **减法与类型**：加代码前先看能删什么；最小 diff；用类型与状态机让非法状态写不出来。
3. **行为接缝**：测试走最高且最少的公开入口，只测用户可见行为，不锁死内部实现。
4. **失败两次测前提**：同一前提卡住 2 次，停下写出隐含前提并直接验证前提本身，绝不打第 3 个补丁。
5. **守住主上下文**：重搜索与大文件扫描丢给子 Agent（或 `fusion-core explore`）；完成一个可验证切片后开干净会话继续。

## 路由表（每次只读当前命中的一张卡或一个技能）

| 触发场景 | 立即读取并执行 |
|---|---|
| 新想法起手、模糊需求需要翻译对齐并定体验目标 | `playbooks/1-align.md` |
| 复杂/多分支需求需要彻底追问清空假设 | `skills/grill/SKILL.md` |
| 对齐/追问完成，收束成当期临时工单并分流长期偏好（默认主力） | `skills/to-decision/SKILL.md` |
| 需要正式完整规格用于外部评审或发 Issue | `skills/to-spec/SKILL.md` |
| 拿不准逻辑状态或 UI 风格，需要跑可抛弃原型或多方案赛马 | `skills/prototype-arena/SKILL.md` |
| 搭建/同步项目验收 `.l2ec/verify/` 并进入迭代构建 | `playbooks/2-build.md` |
| 里程碑或关键交付：对抗审查 + 用户试玩双评分 + 关临时工单 | `playbooks/3-gate.md` |
| 单独触发品味评估（体验目标 / 交付分 vs 作品分 / 反向挑战） | `skills/taste-gate/SKILL.md` |
| 排障除根、建立防错检查、写入/删除唯一编号 ADR | `playbooks/4-correct.md`（或直呼 `skills/correct/SKILL.md`） |
| 离开回来需要大白话 + 截图进展简报 | `skills/ketchup/SKILL.md` |
| 上一条回复技术黑话太重，需零术语重说 | `skills/bro/SKILL.md` |
| 任务结束后复盘改进 L2EC 本体并清理无用规则 | `skills/reflect/SKILL.md` |
| 提炼或更新用户偏好的工作方式与提示词固化进 L2EC | `skills/tune-mode/SKILL.md` |
| 单 Agent 长时间无人值守，需防作弊追加式审计日志 | `addons/show-me-your-work/SKILL.md` |

## Fusion 感知开关（检测到 `fusion/local.json` 为 `enabled: true`）

开启 `lyfusion` 时，L2EC 自动让出执行与单任务常规审查层，绝不双写或抢活：
- **验收脚本**：lead 不手写测试或 `.l2ec/verify/`，通过 `delegate` 派助手写并登记进 `fusion/config.json` 或 `## checks`。
- **原型赛马**：放在 `/fusion on` 之前，或经 `fusion-core` 在隔离目录由助手执行。
- **审计与单任务审查**：单任务审查与自检让位给 `lyfusion` 审查包 + `brief_check`；不启用 `show-me-your-work`；`3-gate` 聚焦跨任务里程碑整体验收与 `taste-gate`。
- **探索与守则**：lead 用 `fusion-core explore` 护上下文，不下发额外助手守则。
- **持久偏好与 ADR**：直接写入 `fusion/decisions.md`（严控极简，过时即删），`AGENTS.md` 仅留指针指向它。
- **防卡死**：同一问题 `revise` 2 次未解决即触发「失败两次测前提」，不机械发第 3 轮撞上限；推荐配合 `pushback on`。

## 协作与安全边界

- 仅引用本轮实际读过的技能或证据指针（commit SHA、`file:line`、命令输出、截图路径）；空口判断不算证据。
- 非 Claude 的 Agent 与脚本严禁调用 Claude、严禁读取 `~/.claude/`、AppData Claude 目录、Codex `auth.json` 及 `~/.gemini` 凭据。
- 对外推送、删除已有用户文件、修改项目目标边界前先征得用户同意；可逆小事直接决定并推进。
