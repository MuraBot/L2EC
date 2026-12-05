---
name: prototype-arena
description: "Build fast throwaway prototypes (logic single-HTML or toggleable UI variants) or run a multi-approach arena to settle design and feel questions with real runnable artifacts instead of prose debate."
disable-model-invocation: true
---

# Prototype & Arena（用活东西拍板）

原型是**用来回答一个具体设计问题的可抛弃代码**，绝不靠纸上辩论猜体感。

## 第 1 步：选分支（问题决定形态）

- **测逻辑 / 状态模型**（「这套状态流转/数值规则对不对？」）：做 1 个双击或单命令即可跑的独立 HTML / 脚本，每次操作后把**完整内部状态直接打印在屏幕上**。
- **测 UI / 体感**（「长什么样、怎么交互最顺手？」）：在项目现有路由或独立预览页里做 **2~3 种风格截然不同的变体**，提供一键切换栏直接对比。
- **Arena 多方案赛马**（没先例的关键设计）：并行跑出 2~3 个不同方向的小实现，让用户实测选 1 个最优底子，把落败方案的亮点嫁接进去。

## 第 2 步：极速铁律

1. **生来可抛弃**：命名清晰标出 prototype/spike，零正式测试、零持久化（状态放内存或标明可清空的 scratch 文件）、零多余抽象，几分钟跑出能摸的活东西。
2. **一条命令启动**：提供唯一可直接运行的启动命令或双击路径，不让用户折腾环境。
3. **Fusion 感知**：若项目已开启 `lyfusion`，不在主工作区绕开引擎乱写代码；在 `/fusion on` 前完成探路，或经 `fusion-core` 派助手在隔离目录产出变体。

## 第 3 步：收尾不污染 `main`

1. 用户拍板后，把验证过的核心结论（或精简状态机/类型片段）合入当期工单与正式代码。
2. 原型代码本身提交到一条**废弃分支（例如 `spike/<topic>`）**留作原始出处指针，**从 `main` 清干净**，绝不让半成品留在主干误导后续 Agent。
