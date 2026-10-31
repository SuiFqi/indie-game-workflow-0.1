---
name: game-build-delivery
description: 游戏本地构建交付：按约定范围交付原型、测试版本或完整游戏的可编辑工程及本地可玩形式；需要时生成目标平台游戏包，记录版本、启动说明和实际 QA 状态。
---

# Game Build Delivery


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Deliver the agreed local playable result and editable source without redesigning the game. Produce target-platform packages when requested; an editable runnable project may be the agreed delivery form. Full-game local acceptance requires the applicable QA evidence. Storefronts, marketing and public release are outside this skill.

## Stage type
PRODUCTION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Specified source/playable build version, available QA results, target platform/configuration, toolchain and dependency requirements, delivery scope and applicable asset/use permissions. Inputs for an ACCEPTED complete-game delivery must satisfy accepted G5 scope; LIMITED handoffs may supply existing work with pending Gate criteria; provisional test packages retain their declared limitations.

## Outputs
Actual versioned local delivery (project and requested package) with file hashes, source revision, build configuration/commands, startup instructions, dependencies, known issues and delivery-form QA evidence or pending status.

## Upstream
Godot Game Production (Godot) or Game Implementation (other engines); Game QA

## Downstream
Game QA; Game Project Core; User

## Canonical artifact
Local Game Delivery

## Allowed transformations
- Clarify and structure information inside this owner's scope.
- Preserve confirmed upstream decisions.
- Record assumptions explicitly when unavoidable.
- Return upstream when a required decision belongs elsewhere.

## Non-responsibilities
- Do not redesign upstream decisions.
- Do not present producer checks as independent QA; apply the recorded acceptance profile.
- Do not create project-wide rules for one-off defects.

## Entry conditions
The requested inputs are sufficient and current for a scoped test package. Test packaging can support prototypes, G3 or G5; it does not require G5 acceptance. An ACCEPTED complete-game delivery requires accepted G5 scope and relevant resolved defects; bounded prototype/test and LIMITED source/playable handoffs do not. Record profile, handoff_status and outstanding criteria under `references/gate-protocol.md`.

## Workflow

When reviewing the actual delivered form is requested, `game-package-check` is an optional QA method under the existing game-qa owner; see `references/task-routing.md`. It does not build/export a package or become another delivery owner. Reuse current coverage but validate the actual delivered form.

Use `references/runtime-evidence.md` and optional `scripts/runtime_evidence.py` when running the actual delivered form or checking its evidence inputs. Include the delivered executable/packs and applicable configuration in the explicit source inventory; editor/source-only evidence cannot establish package behavior.
1. Resolve the exact source revision, target/configuration, matching export templates/SDKs, toolchain, required assets and user-authorized delivery action. Distinguish a directly runnable result from a resource-only pack or archive that still needs a runner; verify the actual startup dependency.
2. Resolve the agreed delivery form. For an editable-project handoff, verify source restoration and launch as applicable; export a package only when requested. Build/package from the declared accepted inputs and configuration; preserve the previous package. Packaging preserves approved content and priorities rather than opportunistically redesigning them. Record actual failures and any measured budget gap.
3. Keep required source assets, import settings and companion packs/libraries in the delivery inventory. Identify required external tools and remove accidental reliance on undeclared absolute paths; check restoration in a fresh location when that dependency risk is material. Fingerprint the delivered project and any requested package; include launch/install prerequisites, known limits and applicable third-party notices.
4. Route the exact delivered form to game-qa for startup and scoped runtime checks, stating promised devices/input and representative coverage. A packaged delivery needs execution of that package; editor checks alone are insufficient. For material reproducibility risks follow the fresh-source restoration check in `references/qa-protocol.md`.
5. Carry the existing coverage/finding ledger into delivery QA. Reuse unaffected gameplay evidence with its scope, regenerate identity and required checks when bytes change, and bind G6 evidence to the actual delivered project and any requested package. Routed or claimed-fixed blockers remain open until retested.
6. Deliver files and instructions with truthful QA status. Include the editable source path, launch controls and declared device/input coverage; completion is local handoff.

## Exit conditions
The agreed local playable result, editable source and reproducible delivery record exist. Test packages may be delivered with declared pending checks; G6 requires current review under the recorded acceptance profile, actual validation of the delivered form and required blockers closed. Delivering a LIMITED handoff does not claim G6 PASS or full completion.

## QA evidence
Source revision, engine/toolchain/dependencies, build or launch command/configuration, delivery inventory/hash, target environment and linked smoke/retest record for the delivered form.

## Required references
- `references/godot-4.md` when setting up, implementing, importing, testing or exporting a Godot project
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
For ACCEPTED completion, the recipient can locate, edit and launch the agreed local result with supplied instructions and the required criteria pass. A LIMITED handoff instead identifies actual files, checked/unchecked behavior, missing evidence and its owner/next action; it makes no unsupported launch or completion claim.

## Task-relevant additions

- Read `references/production-planning.md` when the task involves sustained development, content expansion or complete-game scope.
