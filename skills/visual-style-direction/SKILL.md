---
name: visual-style-direction
description: 游戏视觉风格方向（DECISION）：推荐与对比美术风格族、视觉语言、形状/配色/材质/光照逻辑，规范产物为 Visual Direction Decision Record。当用户问「该用什么美术风格」「对比几种风格」时使用。绝不生成图片，也不得从「设计/概念/风格」这类词推断出图授权。
---

# Visual Style Direction


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Recommend and compare visual direction for games, including style families and shared character/environment/UI/VFX language; define reusable principles after selection, not detailed gameplay UI behavior or unrequested generated assets.

## Stage type
DECISION

## Owner
Owns the visual-direction decision space: style families, visual language, shape language, palette logic, material language, lighting language, reference strategy, readability, differentiation, and production implications.

## Inputs
- Project Definition
- Core Experience
- World Design when available
- User-stated visual goals, constraints, target platform, camera, and production constraints

Do not require a complete project before giving an initial style recommendation. Missing information must be marked as uncertainty rather than invented.

## Outputs
The smallest useful decision artifact:
- visual objective
- a small, task-appropriate set of viable style directions when exploration is requested
- visual language for each direction
- shape / color / material / lighting principles
- readability and 2D/2.5D/3D implications
- animation and asset-production implications
- strengths, risks, and trade-offs
- recommended evaluation criteria
- open decisions
- selected direction, only after the user confirms it

## Upstream
Game Project Init; Game Core Design; Game World Design

## Downstream
Character Design; Level Art Direction; Game System Design; Asset Production

## Canonical artifact
Visual Direction Decision Record

## Allowed transformations
- Compare documented or reasoned style directions.
- Translate gameplay and audience requirements into visual requirements.
- Recommend style families without claiming objective superiority.
- Convert a confirmed style into explicit visual principles.

## Non-responsibilities
- Do not generate, render, draw, or edit final images or assets.
- Do not silently select a style when the user asked for options.
- Do not define character-specific anatomy/costume details that belong to Character Design.
- Do not define level-specific layout that belongs to Level Design.
- Do not authorize asset production.

## Entry conditions
A game visual question or direction task exists. Partial project context is acceptable for exploration; no prior Gate is required.

## Workflow
1. Identify the visual problem and constraints.
2. Separate hard requirements from preferences.
3. Propose distinct style directions when selection is requested, considering real-time presentation, required player information, target camera distance and production cost together.
4. Explain shape, value, color, material and lighting choices through the information they should communicate. Specify representative foreground/background and action-feedback comparisons, keeping decorative detail subordinate to the intended hierarchy. Treat reference-game aesthetics and color/emotion associations as contextual choices rather than universal rules.
5. Compare trade-offs without ranking unless the user explicitly asks for a preference; even then, state the reasoning rather than scoring.
6. Ask for selection/confirmation when a downstream design depends on it.
7. When a selection is made, record the confirmed direction and freeze boundary; an options-only request ends with useful options.

## Hard stop
If the user has not explicitly requested image generation/asset production, stop after the requested recommendation or design decision.

## Return-upstream conditions
For a binding direction decision, return consequential unresolved project/platform/gameplay choices to their owner. For exploration, state the uncertainty and compare conditional options when useful.

## Exit conditions
Options answer the request; a confirmed direction can guide applicable character, environment, UI and VFX specifications. Only confirmed choices are production inputs; exploratory recommendations do not require selection merely to finish answering.

## QA evidence
Record decision criteria, considered alternatives, confirmed choice, unresolved assumptions, and source references where applicable.

## Required references
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/visual-direction-protocol.md`

## Acceptance criteria
The decision is within scope, alternatives and production trade-offs are explicit, and each important readability or contrast claim has a relevant viewing condition and proposed check. Mark uninspected runtime behavior and unresolved dependencies before downstream use; a single palette or contrast value does not establish every scene or text condition.
