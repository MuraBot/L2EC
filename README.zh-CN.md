<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="L2EC" width="320">
  </picture>
</p>

<p align="center">
  <strong>面向 Agent 时代的轻量化、低散文项目协作技能。</strong><br>
  让产品自明、代码自解释、结果可独立验证。把上下文当作工程资源，让开发者和编程 Agent 无需原始对话也能从工作树接手。产品有真实的自动化需求时，再提供相应入口。
</p>

<p align="center">
  <a href="README.md">English</a> · 简体中文
</p>

---

随着模型进步，逐步删去不再改善结果的规则和技能，直到不再需要 L2EC。

- **1 个极薄常驻总控**（`skills/l2ec/SKILL.md`）+ **4 张阶段隔离作战卡** + **17 个懒加载单兵技能**（全员配置 `disable-model-invocation: true` 与 Codex `agents/openai.yaml`，按需加载正文）。
- **零 Markdown 格式警察**：不查句长和公文模板，把自动化火力投入项目专属验收（`.l2ec/verify/`）与随技能共置的确定性脚本（`ketchup.py`、`log.py`）。
- **内置品味把关（Taste Gate）**：工程验收保证「做对了」（**交付分**），真实试玩保证「做得好」（**作品分**）。
- **英文指令体 + 中文触发词**：内部规则以精炼英文祈使句写就，省 token 且跨模型遵循更稳；每个技能的 `description` 保留中文触发短语，平时直接用中文沟通即可精准调用。

## 安装

L2EC 遵循开放的 [Agent Skills](https://agentskills.io) 目录规范（`skills/<name>/SKILL.md`），兼容 Claude Code、Codex、Cursor、Antigravity 等工具：

```bash
npx skills add MuraBot/L2EC
```

也可直接克隆本仓库，按需将 `skills/` 下对应目录复制到你的技能目录。

## 技能一览

**可独立使用**（单个目录拎走即用，不依赖其他技能）：

`reframe`、`sharpen`、`insane`、`how`、`unslop`、`bro`、`ketchup`、`prototype-arena`、`taste-gate`、`project-doctor`、`show-me-your-work`、`reflect`

**组合使用**（成套安装发挥完整工作流）：

| 技能 | 建议搭配 |
|---|---|
| `l2ec` | `reframe`、`sharpen`、`insane`、`grill`、`to-decision`、`to-spec`、`prototype-arena`、`taste-gate`、`correct`、`how`、`ketchup`、`bro`、`unslop`、`reflect`、`tune-mode`、`show-me-your-work`、`project-doctor` |
| `grill` | `to-decision`、`to-spec`、`prototype-arena` |
| `to-spec` | `to-decision` |
| `to-decision` / `correct` / `tune-mode` | `l2ec` |

## 仓库结构

```text
L2EC/
├── skills/
│   ├── l2ec/                 # 常驻极薄路由 + 4 张阶段作战卡（1-align ~ 4-correct）
│   ├── reframe/              # 拆清问题、联网查行话与相邻领域类比
│   ├── sharpen/              # 4 道专家深度追问 + 实验与偏好分流的提示词重写
│   ├── insane/               # 妄想级野心提示词改写器（工程/审美通用 + 原意与护栏指标保护）
│   ├── grill/                # 内置设计树 + 前沿层追问
│   ├── to-decision/          # 默认当期临时工单、偏好上限与唯一编号 ADR
│   ├── to-spec/              # 正式细化规格出口
│   ├── prototype-arena/      # 双分支可抛弃原型 + 多方案赛马
│   ├── taste-gate/           # 体验目标、交付分 vs 作品分、反向挑战
│   ├── correct/              # 5 层防错阶梯 + 红灯实证与规则退役
│   ├── how/                  # 只读子 Agent 讲清子系统架构与运行流程
│   ├── ketchup/              # 自带 scripts/ketchup.py，0.5 秒出补课快照
│   ├── bro/                  # 按需零黑话大白话翻译
│   ├── unslop/               # 稳定编号规则清单，去掉文字里的 AI 味
│   ├── reflect/              # 复盘改进 L2EC 本体 + 6 个月漏斗 + 清理 no-op
│   ├── tune-mode/            # 提炼个人偏好与推进节奏固化到 L2EC
│   ├── project-doctor/       # 独立仓库体检与修复交接
│   └── show-me-your-work/    # 可选长程追加式审计日志（自带 scripts/log.py）
├── template/                 # 极薄新项目 3 件套（AGENTS.md、CLAUDE.md、README.md）
├── evals/                    # 减法 Eval 记录
└── tests/                    # 脚本行为与结构完整性测试
```

## 快速开始

1. 使用 `l2ec` 明确目标和验收条件。确认立项后，Build 会引导代理用随技能分发的模板初始化项目规则。手动建项目也可以复制 `template/`。
2. 保留已有约定，填入验证过的启动和验收命令。换会话时，读取当前工作树的 `AGENTS.md` 和有效任务。每次派工都传入规则、范围、验收条件和命令。
3. 项目常驻简短工程原则。接手旧项目、大型重构、合并或里程碑时按需读取详细检查项。以项目自己的类型检查、Lint、测试和用户路径验证交付。

多分支设计可用 `grill`，交互体验不确定时用 `prototype-arena`，通过 `to-decision` 确认当前任务。

## 单独使用 project-doctor

只复制 `skills/project-doctor/` 即可。无需安装 L2EC。扫描器只依赖 Python 3.9+ 标准库，Git 统计需要 Git。默认 `report` 只读，`handoff` 输出交接单，`fix` 仅由代理在授权范围内修改。以下命令从技能目录执行。

```sh
python scripts/scan_health.py "path/to/repo"
python scripts/scan_health.py "path/to/repo" --scope src --format json
python scripts/scan_health.py "path/to/repo" --churn-days 60
```

## 运行自身测试

```powershell
python -m unittest discover -s tests -v
```

仅需 Python 3 标准库，无第三方依赖。

## 借鉴来源与致谢

L2EC 深度借鉴了以下两套开源 Agent 技能体系的核心思想，并按低散文、少跳转的原则做了重组与精简：

- **[pstack](https://github.com/cursor/plugins/tree/main/pstack)**（作者 Lauren Tan `@poteto`；独立镜像 [backnotprop/pstack](https://github.com/backnotprop/pstack)，其中 `bro` 技能原出自 [backnotprop/bro](https://github.com/backnotprop/bro)）：
  - 懒加载的 `skills/<name>/SKILL.md` 目录组织（`disable-model-invocation: true` + Codex `agents/openai.yaml` 护栏）、*“No is an acceptable answer”* 坦诚协作原则，以及紧致祈使句提示词写法。
  - 借鉴与化用的技能及理念：`reframe`、`sharpen`、`how`、`unslop`、`correct`（5 层防错阶梯 + 红灯实证）、`ketchup`、`bro`、`reflect`（6 个月过滤漏斗 + 审批流）、`tune-mode`（化用自 `automate-me`）、`show-me-your-work`（追加式 TSV + 指针式证据）、`arena`、融入 `1-align` 的 `in-your-own-words`、项目专属验收思路（`.l2ec/verify/`），以及多项核心工程原则（*Attack the Premise*、*Subtract Before You Add*、*Laziness Protocol*、*Type System Discipline*、*Test Behavior Not Implementation*、*Guard the Context Window*、*Build the Lever*、*Experience First*、*Redesign from First Principles*）。
- **[mattpocock/skills](https://github.com/mattpocock/skills)**（作者 Matt Pocock `@mattpocockuk`）：
  - 借鉴与化用的技能及理念：`grill`（设计树 + 前沿层追问 + 后台子 Agent 查事实，源自 `grill-me` / `grilling`）、`to-spec`（最高且最少的测试接缝 Seam、禁写易腐化文件路径、原型验证片段例外、临时工单生命周期）、双分支可抛弃原型与废分支归档（源自 `prototype`）、满足 3 条门槛的极简 ADR 与直接删除制（无 `Status` 栏，源自 `domain-modeling` / `ADR-FORMAT.md`），以及 `writing-for-agents` 中的技能写作心法（按序列拆分防抢跑、Leading words、清理 no-ops）。
- **L2EC 自身整合与扩展**：将高频原则内联进 1 个极薄路由 + 4 张阶段隔离作战卡以消除多余工具调用税；`insane`（受 `@poteto`「delusional prompting」启发，面向工程与创意审美的野心提示词改写器，内置原意不变量、顶级标杆对标、护栏指标防成本转嫁与实证约束）；`to-decision`（按寿命分流当期临时工单、受上限约束的 `AGENTS.md` 长期偏好与唯一递增编号 ADR）；本地聚合脚本 `scripts/ketchup.py`；以及 **Taste Gate**（`taste-gate`：体验目标 + 交付分 vs 作品分 + 反对当前方向的最强理由）。

## 许可证

[MIT](LICENSE)
