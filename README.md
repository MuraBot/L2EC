# L2EC

面向 Agent 时代的轻量化项目协作技能（`LiEC` 的减法重构版）。核心信条：**代码与测试是事实来源，文字只留代码表达不了的目标、偏好与极少数反直觉 Why。**

- **1 个常驻极薄路由**（`SKILL.md`）+ **4 张按阶段隔离的单页作战卡**（`playbooks/`）+ **10 个默认懒加载的按需命令**（`skills/`）。
- **零 Markdown 格式警察**：不检查句长与散文模板，把自动化火力集中到项目专属验收脚本 `.l2ec/verify/` 与确定性工具 `tools/ketchup.py`。
- **原生感知 `lyfusion`**：检测到 `fusion/local.json` 为 `enabled: true` 时自动让出执行与单任务审查层，零撞车、零双写。

## 目录一览

| 路径 | 作用 |
|---|---|
| `SKILL.md` | 唯一常驻总控路由：5 条硬钢钉、零仪式直通线、Fusion 感知开关、路由表 |
| `playbooks/` | 4 张按阶段隔离的作战卡：`1-align`、`2-build`、`3-gate`、`4-correct` |
| `skills/` | 10 个懒加载命令：`grill`、`to-decision`、`to-spec`、`prototype-arena`、`taste-gate`、`correct`、`ketchup`、`bro`、`reflect`、`tune-mode` |
| `tools/ketchup.py` | 0.5 秒确定性聚合 git、Fusion 状态与最新截图路径（Python 标准库） |
| `addons/show-me-your-work/` | 可选外挂：仅单 Agent 长时间无人值守时启用（追加式 TSV 日志 + `log.py`） |
| `template/` | 极薄新项目 3 件套：`AGENTS.md`、`CLAUDE.md`（单行引入）、`README.md` |
| `tests/` | 脚本单元测试与结构完整性测试 |
| `evals/` | 减法 Eval 记录：检验每项机制是否真带来正向收益 |

## 开始一个新项目

1. 复制 `template/` 到你的新项目文件夹（英文、无空格），运行 `git init -b main`。
2. 填好 `AGENTS.md` 的一句话定位和项目初始偏好，直接喊“用 L2EC 立项 / 对齐这个想法”。
3. 复杂需求进入 `grill` 追问，拿不准体感跑 `prototype-arena`，达成共识后用 `to-decision` 落当期临时工单。
4. 需要多 Agent 分工时，在项目内运行 `/fusion on --test "<验收命令>"`，`L2EC` 自动切入 Fusion 感知模式。

## 验证 L2EC 自身

```powershell
python -m unittest discover -s tests -v
```

仅依赖 Python 3 标准库，无需额外安装依赖。
