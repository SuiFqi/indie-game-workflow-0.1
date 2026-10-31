---
name: game-world-design
description: 游戏世界设计：定义真正影响玩法的世界规则、区域和内容关系；适用于需要世界结构的游戏，不要求抽象玩法补写世界观。
---

# Game World Design


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own world rules, regions, world-facing content logic, and how world structure supports play.

## Stage type
DEFINITION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Project scope, core loop, required world/narrative capability and confirmed constraints. If the game does not need world design, route an N/A decision to project governance.

## Outputs
World Design containing only play-relevant world rules, region/content relationships, progression access and continuity constraints needed by levels or characters.

## Upstream
Game Project Init; Game Core Design

## Downstream
Level Design; Character Design

## Canonical artifact
World Design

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
World design is applicable to the game and requested scope; exploration need not wait for a Gate.

## Workflow
1. Identify which world facts change player choices, navigation, encounters or progression.
2. Define relevant regions, access rules, recurring entities, factions and resource relationships before expanding details. Translate accepted world facts into navigation, encounter or progression constraints; leave unused background outside production dependencies unless background creation is itself requested.
3. Check rules against the core/system behavior; route conflicts to their actual owner.
4. For information conveyed through the environment, identify its playable carrier, where and when it can be perceived, and the observation that would show whether players inferred the intended relationship. Mark material historical, cultural or ecological assumptions for topic-specific verification. Hand off the smallest usable specification and its actual consumers; preserve unresolved optional lore outside production prerequisites.

## Exit conditions
The relevant level/character owners receive usable world constraints. N/A projects continue without a World Design artifact.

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
World rules support the scoped play and do not contradict accepted mechanics or impose unnecessary lore dependencies.
