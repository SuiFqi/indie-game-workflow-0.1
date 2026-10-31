---
name: game-implementation
description: 游戏实现入口：识别引擎并执行非 Godot 项目的代码、场景与运行修复；Godot 工程制作转交 godot-game-production。支持批准规格或获授权的有界原型，记录实际运行证据。
---

# Game Implementation


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Translate confirmed design and asset specifications into a playable build without silently changing design intent.

For Godot scene/project production or runtime repair, route directly to `godot-game-production` as the single technical production owner. Do not run a second competing implementation pass here. If that skill is unavailable, report the missing route and deliver an explicit handoff rather than claiming it ran. Non-Godot work follows this skill's workflow.

## Stage type
PRODUCTION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Approved relevant behavior/level/asset specifications OR an authorized bounded prototype brief; current source project, engine/dependency versions, available assets and target environment.

## Outputs
For non-Godot tasks: actual source/engine project changes and a runnable prototype or build, plus a delivery record with exact revision, startup/build instructions, executed checks, evidence and remaining limitations. For Godot, return the handoff to `godot-game-production`; this entry does not author a second build or Playable Build record.

## Upstream
Game System Design; Level Design; Character Design; Asset Production

## Downstream
Game QA; Game Build Delivery

## Canonical artifact
Playable Build

## Allowed transformations
- Choose architecture, code structure and technical mechanisms that preserve the accepted behavior and project conventions.
- Use declared placeholders and temporary parameters in authorized prototypes; do not promote them into final design without acceptance.
- Fix implementation defects within the accepted task; return changes to locked gameplay/creative intent to their owner.

## Non-responsibilities
- Do not redesign upstream decisions.
- Do not present producer checks as independent QA; apply the recorded acceptance profile.
- Do not create project-wide rules for one-off defects.

## Entry conditions
For a prototype: authorized bounded brief with hypothesis, constraints and observation criteria. For slice/content work: relevant specifications are approved and current. G3 is the result of slice implementation and review, never its entry condition; full expansion follows accepted G3 scope.

## Workflow

For bounded execution or content-bound evidence use `references/runtime-evidence.md` and optional `scripts/runtime_evidence.py`. Existing engine runners may remain; adapt their real summaries rather than assuming this helper understands them. Godot production still routes to its sole owner.
1. Inspect the existing project and its instructions; record engine/toolchain versions and a reproducible run/build path.
2. Lock the current accepted requirements, then map them to the smallest code/scenes/data changes and checks. For revisions apply LOCK / TARGET / RETURN_UPSTREAM and the state/dependency closure from `references/change-impact.md`; preserve existing architecture unless required.
3. Act as the integrator for the requested runtime changes. Consult only needed owner decisions against the same baseline; implement the scoped input/state/consequence/feedback chain with declared placeholders/assets. Choose a state representation that prevents illegal combinations without adding an unnecessary architecture. Use the existing engine loop and separate input, simulation updates and presentation where their timing differs; check applicable load/frame-step effects on movement and timers. Reuse unchanged accepted decisions instead of rerunning all owners.
4. Execute available startup and affected behavior checks. Check applicable repeated input, interruption, state transitions, completion/failure, retry and persistence against the accepted rules. Bind reproduction and relevant regression results to the changed version; report unavailable runtime/device access as NOT_RUN.
5. Deliver actual source/build paths, identity, commands and evidence. Account for each approved scoped requirement and each material new behavior; include missing/approved-deferred coverage and NOT_RUN checks. Keep review/resume notes in records, not gameplay data.
6. Route exact artifact versions to QA, level/core observation or build delivery. Self-check completion does not declare independent Gate PASS.

## Exit conditions
The requested runnable result is supplied and its actual execution status is explicit. If runtime/build access is missing, deliver authorized source work with the remaining blocker; do not call it a validated playable build.

## QA evidence
Record source/build identity, environment, commands/actions, observations, logs or captures, changed behavior and NOT_RUN checks. Preserve evidence for unchanged accepted scope.

## Required references
- `references/godot-4.md` only when Godot environment inspection is needed for routing; Godot production belongs to `godot-game-production`
- `references/change-impact.md` for a revision or performance repair
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback

## Return-upstream conditions
Use `RETURN_UPSTREAM` when a required decision/specification is unresolved, contradictory, stale, or owned by another Skill. Do not resolve it implicitly.

Return when:

- a required decision is undefined upstream;
- the requested change would alter a frozen upstream decision;
- contradictory inputs exist;
- implementation requires inventing design intent outside this owner's scope.

## Acceptance criteria
The result can be reproduced from supplied project and instructions in the declared environment; scoped behavior matches its contract. Missing actual execution cannot be reported as runtime PASS.
