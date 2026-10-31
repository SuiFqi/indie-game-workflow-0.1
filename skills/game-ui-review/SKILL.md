---
name: game-ui-review
description: "游戏 UI 只读审查专项：检查指定菜单/HUD的焦点、导航、返回、暂停恢复、文本和已承诺输入；报告复现与未测项，不修改界面或追加设备要求。"
metadata:
  role: task
  owner: game-qa
---

# Game UI Review

This is a bounded task method under `game-qa`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/interaction-checks.md` and `references/qa-protocol.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Exact screen/build, accepted flow and supported inputs/viewports, reproduction or requested UI question, current evidence and finding ledger.

Update the owner's existing QA Record with exact target identity, expected/observed results, evidence and continuing finding IDs. Declare producer/reviewer and self-check versus independent review honestly.

## Method

1. Identify the player task and required entry, confirm/cancel/back and return state. Use only the promised input/device and applicable content/viewport conditions.
2. Inspect saved screen structure and actual execution paths where available; check initial focus, navigation, popup/pause close and control/focus restoration.
3. Exercise relevant repeated or held input and state transitions. An isolated signal test is not proof of keyboard/gamepad navigation; label the actual input method.
4. Inspect actual rendered text/layout and required non-color/scale/motion cues. Apply accessibility criteria that belong to this project, not a universal feature list.
5. Record expected versus observed, exact steps/environment and supported/untested scope. Route source repairs to implementation and unresolved interaction intent to system design.

## Boundaries

Write only QA/evidence records or isolated diagnostic harnesses under the task's evidence directory. Preserve reviewed source and player saves. Use godot-ui-implementation only when a separate repair is authorized; this review does not grant that write authority.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

