---
name: godot-game-production
description: "Godot 游戏工程制作与局部修复：搭建可编辑节点和白模，整合角色与物件，制作摄像机及动画，完成输入、碰撞、交互和运行调试。用于制作或修改 Godot 工程、场景、可玩 Demo；纯玩法策划、QA、反馈归因和本地构建交付由对应 owner 负责。"
---

# Godot Game Production


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Stage type
PRODUCTION

## Canonical artifact
Playable Build

## Upstream
Accepted scoped core/system/level specifications and applicable asset/visual specifications, or an authorized bounded prototype brief. Only actual consumed versions become dependencies.

## Downstream
Game QA; Game Build Delivery; Game Feedback Loop when feedback analysis is requested.

## Mission and owner

Turn an approved scoped requirement or an authorized prototype brief into an editable, runnable Godot project. This is the Godot technical production owner; `game-implementation` routes Godot work here and remains the general implementation entry for other engines. One task has one production writer, even when several pass contracts are used.

Use this skill directly for a bounded Godot task; a separate invocation of the full game workflow is unnecessary. Apply `references/core-workflow.md` and `references/skill-contract.md` only to the applicable authorization, identity and handoff needs. Preserve existing project conventions and accepted requirements. An authorized prototype may precede formal milestones.

## Inputs and inspection

Inspect the actual game project, its AGENTS.md and available accepted specification or bounded brief. Resolve engine/edition/language, source revision, target viewport/input/platform, existing scenes, reusable resources and current behavior. Read `references/godot-4.md` for environment, saved-scene and execution evidence requirements. Missing visual/runtime access limits evidence; it does not turn a source review into an execution claim.

For a repair, identify the failing scene/node/resource, reproduce when possible, preserve an accepted revision and freeze unaffected behavior. Apply `references/change-impact.md` only to the necessary state/dependency closure. Ask for a missing decision only when it changes the intended result or scope.

## Task-sized passes

For a separately callable graybox, actor, camera, animation or UI implementation method, select only the relevant entry under `references/task-routing.md`. Stay in this owner for tiny repairs or compound integration; separate task names do not require separate agents, repeated authorization or duplicated runs.

For actual command/test runs, frame capture or evidence freshness, use `references/runtime-evidence.md` and the optional bundled `scripts/runtime_evidence.py`. Load `references/godot-topics.md` only for a needed language/rendering/native/network topic. These tools add no Gate and do not replace actual inspection or user/player observations.

Read `references/godot-production.md` only for the relevant pass:

- scene/graybox: trustworthy scale, routes, surfaces, collisions and editable organization;
- reusable actor/prop: keep scene dependencies explicit and overrides in project-owned wrappers; check import settings and reimport before relying on scale, materials, clips or instance-local state;
- camera: establish the active viewport and current camera before tuning projection, view, clipping, limits or smoothing; test target visibility, transitions and restart recovery at the project's framing;
- animation: use a simple playback player where sufficient, or the existing animation tree for needed blending/transitions; choose one playback and one movement authority, then test start/stop, interruption, repeat and physics contact;
- interactive draft: input, consequences, feedback and retry, with only the fidelity needed to judge the task;
- local revision: implement the authorized bounded repair and return actual before/after evidence to feedback or QA.

Run only the requested passes. Reuse compatible project resources before building replacements. Libraries, editor plugins and external assets are candidates whose availability and compatibility must be verified, not mandatory dependencies. New reusable tools are justified by a repeated need, not by the existence of this skill.

## Editable result

Deliver editable scenes, reusable resources, scripts or generator/configuration sources according to the project contract. Expose useful tuning where appropriate and preserve legitimate runtime generation. Apply the persistence checks in `references/godot-4.md` to authored scenes that must be saved; a fixed pre-run node hierarchy is required only when the project explicitly requests it.

## Production workflow

1. State the bounded result and testable success criteria from the user's brief or accepted specification; identify locks, useful provisional choices and missing material inputs.
2. Build or repair only the relevant pass in the actual project. Map devices to project actions and choose event callbacks or state polling for their semantics; let UI-consumed actions stay consumed across menu/pause return. Choose area detection, static, rigid or controlled character bodies by behavior, with appropriate shapes, layers/masks and physics timing. For ray/area interaction queries, separately check distance, occlusion, target validity and allowed state. Keep source scenes, scripts and assets in engine directories.
3. Reload saved scenes or generator configuration and verify relevant bindings, explicit dependencies and adjustable properties. Run the project's actual engine executable and record its version/edition. Exercise applicable repeated/held input, menu/game input leakage, collision corners/slopes, trigger boundaries, invalid targets, interruption and retry. For performance faults, reproduce under comparable viewport/load conditions and use the relevant debugger or profiler before attributing cost; preserve diagnostics and retest the original case. Keep execution, rendered/audio inspection and untested observations distinct.
4. For visual work, provide a reviewable runtime capture or diagnostic view when capture and inspection are available, tied to source identity. Leave visual inspection NOT_RUN when unavailable. A capture supplements rather than replaces the runnable project.
5. Deliver scene/project paths, controls, expected task and evidence limits. Route requested independent QA to `game-qa`, final packaging/export to `game-build-delivery`, and feedback analysis to `game-feedback-loop` when those owners are available; otherwise provide a concrete handoff without claiming their work ran.

## Outputs

Deliver the actual editable project changes and a concise existing-project delivery record or chat handoff: exact source identity, scene to open, controls/tunable nodes, executed checks and remaining blockers. A small local repair does not require a new report hierarchy or acceptance Gate.

## Acceptance criteria

Success means the requested source changes exist, the editable source meets the project's agreed delivery requirements, scoped behavior preserves accepted intent, and claimed execution is supported by actual observations. Distinguish producer self-checks, independent QA, rendered inspection and human playtest. With no runtime, supply authorized source changes and label runtime validation NOT_RUN.

## Boundaries and return conditions

This skill implements gameplay decisions; it does not silently redesign them, choose final art identity, claim independent QA, publish, or modify other skills. Asset production owns new external source art/animation files (for example authored rig clips or sprite sheets); this owner imports and integrates them, and owns Godot-native property tracks, playback timing and state/physics binding. Editing an external source clip returns to its asset owner. Gameplay visual effects and animation remain subordinate to the accepted information and state rules.

Return an unresolved gameplay or creative decision to its owner when implementation would change locked input semantics, routes, dimensions, outcomes or identity. Report exact missing tools/assets when they block execution. Keep unrelated approved work intact. Feedback intake and reusable-method promotion belong to `game-feedback-loop` and `references/feedback-protocol.md`, not automatic self-modification here.

At handoff register `artifact_type: Playable Build`, `owner: godot-game-production`, exact source identity, consumed versions, current states and criterion evidence in the existing record under `references/skill-contract.md`. Source-only work retains execution NOT_RUN. QA owns the separate QA Record; delivery owns Local Game Delivery.
