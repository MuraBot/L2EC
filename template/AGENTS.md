# <项目名>

> 一句话说明：这个项目是什么、给谁用。遵循 L2EC 工作流；若项目启用了 `lyfusion`，单任务执行与审查以 `lyfusion` 为准。

## Run & Verify

- 启动：`<启动命令>`
- 验证：`<一条命令跑完测试 / lint / .l2ec/verify/>`

## Preferences

> 仅记录跨多轮生效、且代码/类型/lint 表达不出来的长期用户偏好（硬上限 ≤ 10 条，每条 1 行）。
> 一旦某条偏好能被架构、类型、lint 或测试自动卡死，立刻从这里删除。
> 开启 `lyfusion` 时，此处只写一行 `见 fusion/decisions.md`，绝不双写。

- （示例：优先成熟现成库，不造轮子）

## Architecture Whys (ADR)

> 仅在同时满足「难撤回 + 反直觉 + 有权衡」时按需在 `.l2ec/adr/` 记 1~3 句唯一编号记录（`D001`…）；过时直接删除旧条，不留 `Status`。开 `lyfusion` 时直接并入 `fusion/decisions.md`。
