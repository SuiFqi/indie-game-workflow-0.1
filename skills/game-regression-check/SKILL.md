---
name: game-regression-check
description: "游戏回归专项：针对已修问题复测触发条件、相关状态边界与正确行为 KEEP，沿用缺陷ID和版本证据；不默认重测全项目或把修复声明当关闭。"
metadata:
  role: task
  owner: game-qa
---

# Game Regression Check

This is a bounded task method under `game-qa`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/change-impact.md` and `references/qa-protocol.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Baseline/candidate identities, stable finding IDs, reproduction, actual changed closure, existing current coverage and protected KEEP behavior.

Update the owner's existing QA Record with exact target identity, expected/observed results, evidence and continuing finding IDs. Declare producer/reviewer and self-check versus independent review honestly.

## Method

1. Resolve the same finding ledger and accepted contract. Identify triggering case, changed producer/consumers and only relevant state boundaries.
2. Choose KEEP cases that would expose collateral changes; reuse unaffected verified coverage with a no-impact reason rather than restarting the whole project.
3. Execute the original reproduction on the candidate and the selected KEEP/boundary cases under recorded starting state/input/environment.
4. Check relevant imported/final assets or delivered-package differences when those changed; old placeholder/editor evidence does not automatically cover new bytes.
5. Close a finding only on version-bound retest evidence. Failed or unavailable checks remain OPEN with the next responsible action; report scoped acceptance and omissions.

## Boundaries

The reviewer does not implement the repair or broaden it. A user preference may set the local target but cannot transform unexecuted checks into PASS; this task adds no milestone.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

