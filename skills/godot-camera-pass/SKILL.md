---
name: godot-camera-pass
description: "Godot 相机专项：修复或制作已定跟随、边界、遮挡、切换和重生恢复，保留玩家控制与事件时序；不重做关卡、战斗或剧情镜头决策。"
metadata:
  role: task
  owner: godot-game-production
---

# Godot Camera Pass

This is a bounded task method under `godot-game-production`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/godot-4.md` and `references/godot-production.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Existing rig and scene, fixed/follow/player/cinematic intent, target viewport/input and a reproducible camera condition.

Deliver the actual saved editable project changes and scoped producer checks as part of the owner's Playable Build. Keep one integrator for the target.

## Method

1. Identify the failing visibility/control condition and protected behavior. Reuse the existing rig and choose only parameters/nodes needed for this camera.
2. Implement the smallest camera change; preserve accepted event timing and input semantics. Use the project's appropriate Camera2D/Camera3D conventions.
3. Exercise movement/turning and relevant walls, bounds or target changes. For smoothing, check the actual time response instead of treating one still as motion evidence.
4. Test relevant respawn/teleport and, for a cinematic, skip/interruption and restoration of player control. Do not add these systems if the task does not use them.
5. Capture and inspect the actual viewport/state when available. Deliver changed rig nodes/tunables, reproduction actions, before/after observations and KEEP results.

## Boundaries

A camera repair cannot silently change routes, player speed, gameplay visibility rules or approved story/cut timing. A cinematic render does not prove gameplay-camera responsiveness.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

