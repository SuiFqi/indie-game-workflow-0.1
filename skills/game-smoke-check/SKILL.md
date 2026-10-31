---
name: game-smoke-check
description: "游戏冒烟专项：实际验证指定构建的启动、主动作、反馈和相关重试路径，识别崩溃、超时与零用例；不替代完整回归、真人体验或修复实现。"
metadata:
  role: task
  owner: game-qa
---

# Game Smoke Check

This is a bounded task method under `game-qa`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/qa-protocol.md` and `references/runtime-evidence.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Exact runnable target, engine/runner, scoped critical path and expected outcomes; use existing test setup when available.

Update the owner's existing QA Record with exact target identity, expected/observed results, evidence and continuing finding IDs. Declare producer/reviewer and self-check versus independent review honestly.

## Method

1. Select the smallest startup -> primary action -> visible consequence -> relevant completion/failure/retry path from the accepted scope.
2. Run the actual declared build/scene and existing relevant automated tests with a bounded command. Retain raw diagnostics, executed-case counts and source/build identity.
3. Treat timeout, crash, failed assertions and missing required resources as observed failures. Zero executed cases or unavailable execution cannot produce runtime PASS.
4. Exercise the path itself, not only import/parse. Inspect required rendered/audio output through real accessible observations; a log cannot establish a visible cue.
5. Record expected/observed results by criterion, failures and untested paths in the existing QA ledger. Route repairs; reuse still-current regression/UI evidence rather than running it twice.

## Boundaries

Smoke is scoped critical-path validation, not all-feature QA or a player-understanding study. Do not repair the reviewed game or install a new test framework merely to claim this task completed.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

