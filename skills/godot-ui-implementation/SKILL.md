---
name: godot-ui-implementation
description: "Godot UI 实现与局部修复：按已定交互制作菜单/HUD，修焦点、返回、暂停及输入绑定；用于修改界面行为，不替代只读 UI 审查或重选视觉风格。"
metadata:
  role: task
  owner: godot-game-production
---

# Godot UI Implementation

This is a bounded task method under `godot-game-production`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/godot-4.md` and `references/interaction-checks.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Approved screen/flow or bounded repair, supported inputs/viewports, existing Control scenes, state owner and expected entry/return behavior.

Deliver the actual saved editable project changes and scoped producer checks as part of the owner's Playable Build. Keep one integrator for the target.

## Method

1. Reproduce the specific screen/input defect and identify accepted confirm/cancel/back/pause behavior. Route missing interaction decisions to system design, not to a guessed UI redesign.
2. Reuse editable Control scenes and existing themes/resources. Keep game state in its accepted owner; UI submits actions and displays results through the existing interface.
3. Implement only the required focus, navigation, text/layout or signal change. Inspect focus neighbors and process/pause modes only where relevant.
4. Exercise supported input actions from screen entry through popup/pause close and back to a usable target; include repeated open/close and relevant held-input behavior.
5. Inspect actual text/layout at promised viewport/content extremes. Deliver changed nodes/scripts, scoped input/state evidence and unchanged KEEP behavior.

## Boundaries

Do not add gamepad support, localization, a new UI framework or an art direction without project scope. This is production self-check, not independent QA; review-only requests use game-ui-review.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

