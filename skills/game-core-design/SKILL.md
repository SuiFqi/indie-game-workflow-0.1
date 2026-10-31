---
name: game-core-design
description: 游戏核心设计：定义主动作、核心循环及可证伪的玩法假设，以有界原型和真实观察支持核心体验决定；用于玩法设计和原型验证计划。
---

# Game Core Design


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own the player fantasy, core loop, primary actions, feedback, reward, and repeatable play value.

## Stage type
DECISION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Project Definition or enough explicitly provisional context for exploration; user goals; any actual prototype/playtest observations.

## Outputs
Core Design: the intended perception -> choice/action -> consequence -> readable feedback loop, approved CORE/SUPPORT priorities, protected experience requirements, a falsifiable gameplay hypothesis and scoped prototype/observation brief.

## Upstream
Game Project Init

## Downstream
Game System Design; Level Design

## Canonical artifact
Core Design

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
Exploration accepts partial context. Formal core definition uses the accepted project scope; no prototype needs G1 to be passed beforehand.

## Workflow
1. State the concrete experience the player should be able to have, then what they perceive, choose/do, change and perceive afterward. Identify CORE versus SUPPORT requirements and use stable scoped labels; distinguish desired experience from verified behavior.
2. Trace the proposed mechanic through the interactions it enables to the intended player experience, and work backward from a failed experience to the interaction or rule that could explain it. Identify the riskiest assumption and the smallest playable experiment that could disconfirm it. Choose a representation that can express that question: a spatial blockout is insufficient when the question depends on representative narrative, art or audio.
3. State actions, completion/failure/retry where applicable, temporary parameters/placeholders, observation criteria and allowed changes. Route authorized implementation directly to `godot-game-production` for Godot, or `game-implementation` for another engine.
4. Give a realistic player task without revealing the solution when testing discovery; when assistance belongs to the intended experience, retain that condition explicitly. Observe actions, stalls and retries before interpreting them, and separate player reports from that interpretation. Record actual participant/task/assistance conditions and behavior using `references/playtest-protocol.md`; use `templates/playtest-record.md` only if an existing core/QA section is insufficient. Compare observations with the intended choice/consequence/feedback chain: did logic run, was the cue available, and what did tested players actually understand? Record KEEP, adjust or abandon at the supported level; a preference is authority, not proof of all players' reactions.
5. Confirm the core loop for the declared scope and submit G1 evidence. Leave untested extensions provisional.

## Exit conditions
A useful hypothesis/brief is delivered; formal G1 acceptance additionally requires the scoped prototype observations specified by the Gate protocol.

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
The loop is executable as an experiment, success/stop criteria are observable, and untested fun/retention claims are explicitly hypotheses.

## Task-relevant additions

- Read `references/playtest-protocol.md` when the task involves player observation or experience across runs/stages.
