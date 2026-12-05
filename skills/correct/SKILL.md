---
name: correct
description: "Eliminate mistakes agents keep repeating in a repo at the highest enforceable level: architecture -> types -> lint -> behavior test -> docs last. Proves each new check fails on a real past mistake and enforces unique ADR numbering + deletion."
disable-model-invocation: true
---

# Correct（5 层防错除根）

假设下一个进入本仓库的 Agent 只读了它打开的那几个文件、会抄最近的范例、会走能编译通过的最短路径。把仓库改到「从单个文件看对，全仓库就一定对」。

## 第 1 步：归类重复错误

查看近期提交、回退、审查意见与绕路注释，把同类错误归类；**出现过 2 次及以上**即构成一类需要除根的错误。

## 第 2 步：在能生效的最高层级永久封死

严格按以下优先级选**最高可行层**：
1. **架构**：每份状态只留唯一所有者，每件事只留唯一写法；删掉容易被抄错的旧接口与死代码。
2. **类型**：用联合类型、严格 Schema 或状态机让错误状态编译不过。
3. **Lint / 静态检查**：报错信息直接点名应该改用的文件、类型或函数；存量较多时先拦截新增。
4. **行为测试**：在公开入口补回归测试；删掉行为坏了还能绿、或一改内部实现就碎的劣质测试。
5. **文档（最后兜底）**：仅当前四层都无法拦截的判断类红线才写文字。若满足「难撤回 + 反直觉 + 有权衡」3 条门槛，按 `playbooks/4-correct.md` 写唯一递增编号 ADR（`D001`…，无 `Status` 栏，代码变道时直接删旧条）。

## 第 3 步：证明红灯 + 清理退场规则

1. **必须实证抓错**：每新增一条 lint 或测试检查，先在真实历史错误或复现用例上证明它**确实会红灯失败**，再证明修复后通过。
2. **规则与执行器配对**：每次把某条文字偏好/规则升格到 1~4 层后，立刻从 `AGENTS.md`（或 `fusion/decisions.md`）删掉那条已经冗余的文字。

## 回复格式

逐类汇报：`错误类与证据指针` → `选定层级` → `为什么更高一层做不到` → `红灯/绿灯验证结果` → `已删掉的旧规则/旧 ADR`。
