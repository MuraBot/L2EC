---
name: to-decision
description: "Synthesize an aligned conversation into L2EC's default lightweight temporary ticket (.l2ec/current.md) and route persistent user preferences or qualifying ADRs to their single source of truth. Do not interview; just synthesize."
disable-model-invocation: true
---

# To Decision（L2EC 默认主力出口）

把刚才已达成的对齐、追问或原型共识，提炼为当期可执行交付清单，并按寿命把每条信息分流到唯一归宿。**本阶段不再反复追问，只做精准提炼。**

## 第 1 步：先定测试接缝（Seam）

在落盘前，先提出验收该功能所需的**最高且最少的公开测试接缝**（优先复用已有入口，理想数量是 1 个），向用户简短确认这处接缝符合预期。

## 第 2 步：按寿命三分流（严禁双写）

### 1. 当期临时工单 → `.l2ec/current.md`（或指定 Issue）
本轮验收变绿 + 用户试玩通过后即删除/关闭，绝不永久沉积在仓库主干。只包含以下 5 块，**严禁写入具体文件路径与实现散文**（例外：若原型已验证出比文字更精确的状态机/Schema/类型片段，只内联决策核心片段并标明来自原型）：

```markdown
# <一句话交付目标>

## 体验目标（供试玩打作品分）
- <感受 1>
- <感受 2>

## 本轮拍板决策
- <选了什么 / 放弃什么 / 原型提炼的关键类型或状态机片段>

## 测试接缝与验收清单
- 接缝：<唯一或最少的公开验收入口>
- [ ] <用户可观察行为 1> —— 验证：<命令或用户试玩>
- [ ] <用户可观察行为 2> —— 验证：<命令或用户试玩>

## Out of Scope
- <这一期明确不做的事>
```

### 2. 本轮新浮现的「长期用户偏好」→ 唯一持久位
只收录跨多轮生效、且代码/类型/lint 表达不出来的长期用户品味与边界（每条 1 行正向钉子短句）：
- **未开 `lyfusion`**：写入项目根目录 `AGENTS.md` 的 `## Preferences`（硬上限 ≤ 10 条）。
- **开启 `lyfusion`（`fusion/local.json` 为 `enabled: true`）**：写入 `fusion/decisions.md`；`AGENTS.md` 只留一行指针 `见 fusion/decisions.md`，绝不双写。
- 跨全工作区的通用习惯留在工作区根级 `AGENTS.md`，项目内不重复抄。

### 3. 满足 3 条苛刻门槛的架构 Why → 唯一编号 ADR（极少触发）
仅当同时满足 **难撤回 + 没上下文显得反直觉 + 有真实权衡** 时，按 `playbooks/4-correct.md` 分配唯一递增编号（`D001`…）写 1~3 句话；推翻旧 ADR 时直接删除旧条，不留 `Status`。

## 完成标准

向用户汇报本次写入/更新了哪几个文件（及如有删掉的旧 ADR），确认后即可进入 `playbooks/2-build.md`。
