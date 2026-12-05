# Playbook 2: Build（立起验收回路 + 小步自证构建）

目标：尽快把目标落成可运行的真实代码、清晰类型与自动化验证回路。

## 启动前检查

1. 读取当期临时工单（`.l2ec/current.md` 或对应 Issue）与 `AGENTS.md`（开启 `lyfusion` 时一并核对 `fusion/decisions.md`）。
2. 检查项目是否存在专属验收入口 `.l2ec/verify/`（或 `AGENTS.md` 中登记的验收命令）。

## A. 单 Agent 模式（未开 `lyfusion`）

1. **先立验收回路**：若缺项目专属验收，优先在第一个可跑通的端到端切片上创建 `.l2ec/verify/`（包含启动、关键 CLI/UI 行为验证、失败退出码、有界面时自动截关键帧），并登记进 `AGENTS.md` 的 `Run & Verify`。
2. **代码即规格**：先定真实语言里的核心类型、Schema 与状态机，让非法状态编译不过；删掉多余样板与复述代码的废话注释。
3. **垂直切片推进**：按测试接缝（Seam）一次只做一个可独立验证的小切片；测用户可见行为而非内部实现；每做完一个切片立刻跑验收并提交，必要时开干净新会话继续下一片。
4. **防卡死**：同一前提下失败 2 次，停下写出隐含前提并写最小实验直接测前提本身；若前提崩塌或涉及范围变更，再找用户。
5. **同步验收脚本**：修改了核心入口、命令或 UI 路径后，在同一改动里同步更新 `.l2ec/verify/`，确保它与代码保持一致。
6. **长程无人值守**：仅当单次连续任务预计超过 1 小时无人看管时，按 `addons/show-me-your-work/SKILL.md` 记录追加式指针日志。

## B. Fusion 感知模式（检测到 `fusion/local.json` 为 `enabled: true`）

1. **领队只做规划与审查**：lead 不亲手写业务代码、测试或 `.l2ec/verify/`；把创建/同步 `.l2ec/verify/` 作为独立 `delegate` 任务派给助手，并把验证命令登记到 `fusion/config.json` 或任务 `## checks`。
2. **按工单逐片派工**：从 `.l2ec/current.md` 拆出可独立验收的小切片，用 `fusion-core delegate` 派发；陌生代码先用 `fusion-core explore` 探路。
3. **防卡死配合**：同一缺陷连续 `revise` 2 次未修好，停止第 3 轮机械返工，立刻测前提本身或修正计划；推荐保持 `pushback on`。
4. **不叠床架屋**：不向助手发额外 `worker.md`，不开 `.l2ec/work-log.tsv`，直接依赖引擎审查包、`brief_check` 与 `fusion/handoffs/`。

## 完成标准

当期临时工单中所有可自动验证条目均在 `.l2ec/verify/`（或项目测试/lint 套件）里真实跑绿，且产出可核对的指针证据（commit SHA、退出码、测试数、截图路径）。
