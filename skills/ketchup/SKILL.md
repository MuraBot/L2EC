---
name: ketchup
description: "Catch the user up quickly after time away: runs deterministic tools/ketchup.py for zero-token state collection, then presents a plain-language summary with screenshots and decisions waiting on them."
disable-model-invocation: true
---

# Ketchup（零废话补课简报）

快速把用户带回项目现场，绝不先花大量 token 漫无目的地翻仓库。

## 流程

1. **先跑确定性脚本**（0 探索 token）：在当前项目根目录运行：
   ```powershell
   python "<L2EC_ROOT>/tools/ketchup.py" --root .
   ```
   脚本在 1 秒内返回：git 分支与未提交改动、最近提交、`git diff --stat`、`.l2ec/current.md` 状态、`lyfusion` 状态（如有）、以及近期截图路径。
2. **只按需补查缺口**：仅当脚本输出里有不明关键点时，才针对性读那 1~2 个文件。
3. **输出三段极简人话简报**：
   - **刚才干了什么**：3~5 条大白话进展（附关键提交号或最新截图路径，零黑话堆砌）。
   - **当前卡在哪 / 风险**：一句话点明现状；没有就写「目前顺畅」。
   - **等你拍板的事**：编号列出需要用户决定的项，每题给选项与你的推荐；没有就写「暂无需要拍板的事项」。
