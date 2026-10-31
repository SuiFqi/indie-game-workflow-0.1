---
name: level-design
description: 游戏关卡设计：确定路线、空间尺度、教学挑战与恢复路径，通过授权白模试验验证玩家能力和空间关系，再交接关卡规格。
---

# Level Design


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own playable space, route, pacing, beats, exploration, teaching, challenge, rest, and reward placement.

## Stage type
DEFINITION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Accepted core/system rules, applicable world constraints, player movement/camera metrics and target level scope; use provisional metrics explicitly for experiments.

## Outputs
Level Design with intended play sequence, routes, spatial metrics, teaching/challenge/rest/reward beats, encounters/checkpoints where needed and a graybox test brief.

## Upstream
Game Core Design; Game System Design; Game World Design

## Downstream
Level Art Direction; Game Implementation

## Canonical artifact
Level Design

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
Enough core/system context for the scoped layout or experiment; final visual style is not required for a graybox.

## Workflow
1. Identify what the player should learn or decide in this space.
2. Separate measured controller capabilities from chosen architectural dimensions. Check applicable turning, passage, jump and camera clearance with the actual controller in a cheap test space; mark uncertain values for a blockout test rather than importing dimensions from another game.
3. Arrange paths, teaching, challenge, rest, rewards and applicable checkpoints as a causal activity sequence: what the player can learn, where they can use it, and how they recover after failure. Choose sightlines, landmarks, lighting or explicit signs for the intended navigation task; preserve intentional uncertainty when exploration requires it.
4. Route authorized graybox construction to implementation. Compare actual traversal and observations against criteria.
5. Use `references/playtest-protocol.md` for route comprehension or cross-level experience claims; separate unassisted behavior, actual help and interpretation. Trace the required teaching/choice/challenge/recovery functions to reachable spaces and feedback. Revise only supported layout issues, then hand off tested metrics, entry/exit state, intent and flexible detail; a path existing does not prove tested players understood it.

## Exit conditions
The layout and verification status are explicit. A production-ready level specification carries tested key metrics or declares remaining blockers for the slice.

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
The intended routes are coherent with player abilities; progression and recovery have concrete tests, and proposed pacing is not mislabeled as measured playtime.

## Task-relevant additions

- Read `references/playtest-protocol.md` when the task involves player observation or experience across runs/stages.
