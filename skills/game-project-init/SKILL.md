---
name: game-project-init
description: 游戏立项：界定体验、范围、资源与平台约束，建立项目入口及适用能力的责任分配，提交 G0 证据；用于新游戏或明确的范围重定。
---

# Game Project Init


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Turn a game idea into a bounded project definition and establish the initial project state.

## Stage type
DECISION

## Inputs
User concept, intended audience/platform, available time/team/resources, existing project constraints and requested scope.

## Outputs
Project Definition, project capability/owner map and a proposed G0 evidence record. Create or merge the game project AGENTS.md using the bundled template; preserve existing project instructions.

## Upstream
Game Project Core

## Downstream
Game Core Design; Visual Style Direction; Game World Design

## Canonical artifact
Project Definition

## Allowed transformations
Clarify goals, scope, constraints, non-goals, target experience, and initial success criteria.

## Non-responsibilities
- Do not prematurely lock character/environment art style unless explicitly requested.
- Do not generate assets.
- Do not design detailed systems or levels.

## Entry conditions
A new game or an explicitly requested scope revision. No prior Gate is required.

## Workflow
For a newcomer, begin with the desired player experience or a reference example, then resolve only what affects the next decision: gameplay type, view/dimension, platform/input, scope and available resources. Distinguish view/dimension from genre instead of requiring terminology. Offer a few meaningful alternatives with costs, feasibility uncertainties and the next needed materials; explain the current learning point through the actual task under `references/core-workflow.md`. Avoid a long intake questionnaire or a prerequisite course. Preserve user decisions on core play, final style and material scope; do not reask settled choices.

1. Describe the main player action, the intended experience and the smallest playable scope, with explicit non-goals. Distinguish an audience supplied by the project from an untested audience assumption.
2. Establish audience, platform, constraints, available tools/resources and observable success criteria. Use effort ranges and explicit assumptions for unknown work; identify the assumption most likely to make the scope infeasible and define a representative, bounded test. Confirm an engine/version when known; otherwise keep the technical choice provisional.
3. Define the complete scoped game and requested local playable delivery, including editable source. For sustained work, initialize the plan location and responsible lead under `references/production-planning.md`; do not invent a deadline or add distribution work.
4. Mark project capabilities required, deferred or N/A: world/characters, UI/input, audio/VFX, saves/progression, accessibility, performance, networking if applicable, and platform delivery. Assign each required capability using the routing matrix.
5. Create/merge the project entry and current artifact index in the game project. Keep reusable skill files unchanged.
6. Ask only for consequential unresolved choices. Record accepted scope and submit G0 evidence to governance; prototype authorization may be included in the user's existing request.

## Return-upstream conditions
Conflicting project-owner decisions or insufficient information to define the project boundary.

## Exit conditions
The approved scope or remaining decision is clear; the next owner can begin a bounded core hypothesis/feasibility task. Governance owns the G0 decision.

## QA evidence
Project definition version, confirmed constraints, non-goals, and open decisions.

## Required references
- `references/routing-matrix.md` when assigning capability owners
- `references/godot-4.md` when setting up, implementing, importing, testing or exporting a Godot project
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback

## Owner
This Skill (`game-project-init`) is the primary owner for tasks inside its declared scope. It does not absorb upstream or downstream authority.

## Acceptance criteria
The definition makes scope, constraints, success criteria, resources and required capability owners usable; irrelevant character/world documents are N/A with a reason, not manufactured.

## Task-relevant additions

- Read `references/production-planning.md` when the task involves sustained development, content expansion or complete-game scope.
