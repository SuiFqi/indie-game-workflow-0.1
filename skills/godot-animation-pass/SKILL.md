---
name: godot-animation-pass
description: "Godot 动画接入与播放专项：修复原生轨道、状态切换、中断及动画与物理的绑定；不默认重做外部动作文件或扩展为完整动作精修。"
metadata:
  role: task
  owner: godot-game-production
---

# Godot Animation Pass

This is a bounded task method under `godot-game-production`, not another owner, approval stage or agent. Direct invocation can complete the task in the current context using bundled references; the parent skill need not be separately installed or invoked.

Read `references/task-routing.md` for the shared task contract. Load only the relevant sections of `references/godot-4.md` and `references/godot-production.md`. Reuse already loaded current decisions. A tiny local task may stay with its owner without a task-entry round trip.

## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Inputs and result

Existing clips/rig and AnimationPlayer/AnimationTree, accepted state/physics semantics, target transition/contact and reproduction.

Deliver the actual saved editable project changes and scoped producer checks as part of the owner's Playable Build. Keep one integrator for the target.

## Method

1. Identify the trigger, action/contact and consequence; locate the existing source clip, state owner and native tracks. Reuse clips before authoring replacements.
2. Choose one playback authority. Use AnimationPlayer for simple playback/property tracks, and the existing AnimationTree only when required; avoid competing direct playback.
3. Declare whether controller/physics or explicitly consumed root motion owns movement. Keep collision and gameplay transitions authoritative under the accepted rules.
4. Test the relevant enter/exit, repeated trigger, interruption, pause/retry and contact conditions. A sampled pose does not demonstrate temporal behavior.
5. Save and reload native tracks/state bindings. Deliver source clip versus Godot-native changes separately, with actual playback/video or explicit NOT_RUN limits.

## Boundaries

New or edited external motion/rig files return to asset-production. Refine body mechanics only when requested or needed to judge the accepted interaction; do not hide a state/collision defect with effects.

For a relevant actual run, capture or content identity check, read `references/runtime-evidence.md` and use optional `scripts/runtime_evidence.py`; preserve the existing runner and check its real results. Preserve accepted scope and existing authorization. Missing access narrows evidence; it does not invent PASS or require unrelated documents. Name the exact next action only for unresolved work.

