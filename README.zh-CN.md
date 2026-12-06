<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="L2EC" width="320">
  </picture>
</p>

<p align="center">
  <strong>面向 Agent 时代的轻量化、低散文项目协作技能。</strong><br>
  代码、类型与行为测试承载真相；文字只留当期目标、长期用户偏好与极少数反直觉 Why。
</p>

<p align="center">
  <a href="README.md">English</a> · 简体中文
</p>

---

- **1 个极薄常驻总控**（`skills/l2ec/SKILL.md`）+ **4 张阶段隔离作战卡** + **11 个懒加载单兵技能**（全员配置 `disable-model-invocation: true` 与 Codex `agents/openai.yaml`，平时 0 上下文占用）。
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

`bro`、`ketchup`、`prototype-arena`、`taste-gate`、`show-me-your-work`、`reflect`

**组合使用**（成套安装发挥完整工作流）：

| 技能 | 建议搭配 |
|---|---|
| `l2ec` | `grill`、`to-decision`、`to-spec`、`prototype-arena`、`taste-gate`、`correct`、`ketchup`、`bro`、`reflect`、`tune-mode`、`show-me-your-work` |
| `grill` | `to-decision`、`to-spec`、`prototype-arena` |
| `to-spec` | `to-decision` |
| `to-decision` / `correct` / `tune-mode` | `l2ec` |

## 仓库结构

```text
L2EC/
├── skills/
│   ├── l2ec/                 # 常驻极薄路由 + 4 张阶段作战卡（1-align ~ 4-correct）
│   ├── grill/                # 内置设计树 + 前沿层追问
│   ├── to-decision/          # 默认当期临时工单 + 偏好/ADR 三分流
│   ├── to-spec/              # 正式细化规格出口
│   ├── prototype-arena/      # 双分支可抛弃原型 + 多方案赛马
│   ├── taste-gate/           # 体验目标、交付分 vs 作品分、反向挑战
│   ├── correct/              # 5 层防错阶梯 + 唯一编号 ADR 删除制
│   ├── ketchup/              # 自带 scripts/ketchup.py，0.5 秒出补课快照
│   ├── bro/                  # 按需零黑话大白话翻译
│   ├── reflect/              # 复盘改进 L2EC 本体 + 6 个月漏斗 + 清理 no-op
│   ├── tune-mode/            # 提炼个人偏好与推进节奏固化到 L2EC
│   └── show-me-your-work/    # 可选长程追加式审计日志（自带 scripts/log.py）
├── template/                 # 极薄新项目 3 件套（AGENTS.md、CLAUDE.md、README.md）
├── evals/                    # 减法 Eval 记录
└── tests/                    # 脚本行为与结构完整性测试
```

## 快速开始

1. 复制 `template/` 为新项目目录（简短英文名、无空格），运行 `git init -b main`。
2. 填写 `AGENTS.md` 的一句话定位和初始偏好，直接让 Agent 按 `l2ec` 对齐想法。
3. 复杂需求用 `/grill` 追问，拿不准体感或状态用 `/prototype-arena` 跑原型，达成共识后用 `/to-decision` 落当期临时工单。

## 运行自身测试

```powershell
python -m unittest discover -s tests -v
```

仅需 Python 3 标准库，无第三方依赖。

## 许可证

[MIT](LICENSE)
