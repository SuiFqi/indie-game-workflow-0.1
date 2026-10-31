---
name: game-system-design
description: 游戏系统设计：将核心循环变成状态、事件、规则及验收场景；按项目需要覆盖 UI 输入、暂停、存档、进度、可访问性和视听反馈要求。
---

# Game System Design


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own gameplay rules and interactions, state transitions, UI/input behavior, progression/save semantics and feedback cue requirements where applicable. Technical architecture remains with implementation.

## Stage type
DEFINITION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Accepted core loop and project capability map; relevant platform/input constraints; prototype observations and requested system scope.

## Outputs
System Design with entities/data, events and state transitions, conditions/effects, parameters, inter-system dependencies and scenario acceptance criteria. Include relevant menu/input, pause, persistence and audio/VFX cue specifications.

## Upstream
Game Core Design

## Downstream
Level Design; Game Implementation

## Canonical artifact
System Design

## Allowed transformations
- Clarify and structure information inside this owner's scope.
- Preserve confirmed upstream decisions.
- Record assumptions explicitly when unavoidable.
- Return upstream when a required decision belongs elsewhere.

## Non-responsibilities
- Do not redesign upstream decisions.
- Do not perform downstream QA as a substitute for independent QA.
- Do not create project-wide rules for one-off defects.

## Entry conditions
Accepted core intent for formal specifications; partial context is allowed for explicitly bounded exploration. Production handoffs identify the approved scope and source version.

## Workflow

Read `references/interaction-checks.md` only for relevant screen/focus/input/accessibility or numeric progression/economy questions. Reuse existing state/acceptance records; do not require a separate UX bible, simulation framework or unsupported device.
1. Start with a compact system outline and reuse confirmed intent; apply the bounded-system coordination in `references/core-workflow.md` before expanding uncertain work. Map the requested player actions to states, events, preconditions, effects and feedback. Use a state table, diagram or similarly clear representation when independent flags would permit contradictory states; keep the representation proportional to the system.
2. Specify parameter meanings, units and applicable constraints, pre-state -> trigger/action -> next-state -> observable feedback, event ordering/counts and completion/failure/retry boundaries. Implementation owns the smallest suitable storage/tuning mechanism. Include pause/resume, scene transition or persistence only where the scoped behavior uses them.
3. Cover applicable input/UI navigation, pause, save/load/progression and accessibility behavior. Where the target player or input scope requires it, specify remapping, alternatives to sustained input, focus restoration and distinguishable feedback, with acceptance scenarios for the actual barrier. Define audio/VFX trigger, priority and intended information; inherit approved visual/audio direction.
4. Map accepted requirement ids/versions to testable scenarios, including meaningful invalid/repeated actions and recovery. Separate protected player choices/consequences from tunable implementation; make any approved omission explicit rather than silently dropping a requirement.
5. When the game depends on progression, economy or repeated runs, specify time-scale and reward/cost hypotheses and the applicable full-run or cross-stage checks under `references/playtest-protocol.md`. Identify affected systems when a rule changes and test the resulting feedback loops and resource sources/sinks under stated assumptions. Balance values and progression curves remain hypotheses until supported by the relevant model or play observations; keep those evidence types separate.
6. Confirm material choices and hand off testable specifications. Do not prescribe unrelated features or a new technical architecture.

## Exit conditions
Applicable rules and acceptance scenarios can drive implementation and QA; the specification supports G2 or a bounded experiment.

## QA evidence
Provide artifact path/version, affected sections, upstream references, unresolved risks, and any assumptions.

## Required references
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
Another owner can determine expected behavior for the scoped actions, state transitions and failure/recovery cases without inventing gameplay decisions.

## Task-relevant additions

- Read `references/playtest-protocol.md` when the task involves player observation or experience across runs/stages.
