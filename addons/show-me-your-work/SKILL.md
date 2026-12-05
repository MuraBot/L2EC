---
name: show-me-your-work
description: "Optional addon for long unattended solo agent runs: maintain an append-only TSV decision/evidence log with pointer-only evidence and require cross-model review against the real run before shipping. Disabled when lyfusion is active."
disable-model-invocation: true
---

# Show Me Your Work（可选长程防作弊外挂）

仅在**未开 `lyfusion` 的单 Agent 长时间无人值守任务**中启用；日常中短任务与开启 `lyfusion` 时无需启用。

## 四条铁律

1. **单一追加日志**：统一写入项目内 `.l2ec/work-log.tsv`，通过 `log.py` 追加行，绝不手工改写历史行。
2. **证据只许是指针，绝不写小作文（Never a paragraph）**：`evidence` 列只能放 commit SHA、`file:line`、脚本命令/退出码或截图路径。
3. **对照真实过程抓造假**：交差前核对本轮实际操作；发现日志与实际不符，**追加一行新记录覆盖旧结论**，绝不篡改历史。
4. **跨模型家族复查**：重要无人值守交付，拉另一家厂商的模型核对 `.l2ec/work-log.tsv` 与实际 diff/截图，自审不算数。

## 用法

```powershell
python "<L2EC_ROOT>/addons/show-me-your-work/log.py" `
  --file .l2ec/work-log.tsv `
  --action "reverted helper canvas layout" `
  --why "headless screenshot rendered blank" `
  --evidence "screenshots/check-01.png; exit=1" `
  --next "added non-empty canvas assertion to verify.py"
```

## 真实样例（锚定坦诚度与密度）

`2026-12-05T01:00:00Z	threw out blank screenshot render	checked real png instead of trusting exit 0	screenshots/m1.png	added pixel variance check to .l2ec/verify/run.py`
