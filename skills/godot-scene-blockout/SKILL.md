---
name: godot-scene-blockout
description: "Godot 场景白模专项：按已定路线与尺度制作或修复可编辑空间、碰撞和交互锚点，验证实际控制器通行；不重新设计关卡或制作完整美术。"
metadata:
  role: task
  owner: godot-game-production
---

# Godot Scene Blockout

This is a bounded task method under `godot-game-production`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/godot-4.md` and `references/godot-production.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Approved route/metrics or a bounded graybox brief, the existing scene/controller, project units and target camera.

Deliver the actual saved editable project changes and scoped producer checks as part of the owner's Playable Build. Keep one integrator for the target.

## Method

1. State the required route, clearance/contact and opening conditions. Keep uncertain measurements provisional; a reference image alone is not an absolute scale.
2. Reuse scene parts and the actual controller/proxy. Build only necessary bounds, surfaces, openings, obstacles and interaction anchors; distinguish visible geometry from collision.
3. Save named editable nodes/subscenes. Reload them before running; check transforms, collision layers/masks and required bindings against the existing project.
4. Exercise the required traversal, contact and relevant retry using the actual controller. A screenshot or geometric gap alone cannot prove the route works.
5. Inspect a useful diagnostic view and the normal player view when accessible. Deliver the scene, measurements, observed paths and explicit untested conditions.

## Boundaries

Level design owns routes and challenge; asset production owns new external art. Return a required change to accepted dimensions, topology or player capability; do not solve it by silently shrinking the player or distorting the camera.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

