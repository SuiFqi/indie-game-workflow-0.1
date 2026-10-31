---
name: godot-actor-integration
description: "Godot 角色或物件整合专项：接入已有模型、子场景和动作，保留控制器、碰撞及交互接口，检查实例状态和重导入；不生成角色资产或重设计行为。"
metadata:
  role: task
  owner: godot-game-production
---

# Godot Actor Integration

This is a bounded task method under `godot-game-production`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/godot-4.md` and `references/godot-production.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Chosen asset/source scene, approved identity and dimensions, existing controller/interface, import settings and scoped interactions.

Deliver the actual saved editable project changes and scoped producer checks as part of the owner's Playable Build. Keep one integrator for the target.

## Method

1. Resolve source identity, units, axes, rig/clip compatibility and the existing controller. Inspect an existing reusable scene before making a replacement.
2. Keep imported content in its source structure; place gameplay bindings in a saved wrapper/inherited scene as appropriate. Preserve UIDs and reproducible import settings.
3. Bind only the required collision, interaction, animation and camera anchors. Expose useful parameters through the existing Inspector/resource conventions.
4. Instantiate two actors when instance independence matters; change one instance's state or tunable and observe whether sharing follows the accepted semantics.
5. Reload and, when reimport is part of the task, reimport the source; test preserved overrides, contacts, interactions and relevant respawn. Deliver source/wrapper paths and actual results.

## Boundaries

This task integrates existing sources. New external art/rig/clip authoring belongs to asset-production. Do not replace a working controller or silently change approved identity/behavior to fit an incompatible asset.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

