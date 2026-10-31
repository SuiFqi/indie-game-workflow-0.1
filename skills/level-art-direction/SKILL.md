---
name: level-art-direction
description: 关卡美术方向（DEFINITION）：拥有可玩空间的视觉规格——环境视觉语言、生物群系差异化、地标、材质、光照逻辑、密度、构图与镜头可读性，规范产物为 Level Art Direction Specification。当需要定义区域的视觉识别与导航可读性时使用。只产出视觉规格，默认不出图。
---

# Level Art Direction


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own the visual specification of playable spaces: environment visual language, biome differentiation, landmarks, materials, lighting logic, density, composition, camera/readability constraints, and environmental asset requirements.

## Stage type
DEFINITION

## Inputs
Confirmed Visual Direction; Level Design; applicable World Design; project constraints.

## Outputs
Level Art Direction Specification containing visual language, palette/material rules, lighting, composition, landmark logic, density, biome variation, camera readability, and asset requirements.

## Upstream
Visual Style Direction; Game World Design; Level Design

## Downstream
Asset Production; Game Implementation

## Canonical artifact
Level Art Direction Specification

## Allowed transformations
Develop environment-specific visual decisions within confirmed project style.

## Non-responsibilities
- Do not select unresolved project-wide art style.
- Do not generate final environment images by default.
- Do not redesign level routes or gameplay pacing.
- Do not perform independent QA.

## Entry conditions
The requested level intent and visual direction are defined sufficiently for formal specification. Exploration can precede formal Gates; route unresolved project style to visual-style-direction.

## Workflow
1. Read level intent and confirmed visual direction.
2. Identify routes, openings, contacts, objectives and camera clearances that art must preserve. Define the visual hierarchy around the gameplay information needed at each point.
3. Define materials, lighting, landmarks, density and applicable region differences. Select navigation cues for the actual moving viewpoint, and distinguish important foreground information from its background under relevant lighting and display conditions.
4. Specify references and asset-production order from those needs. Check representative views or scenes when available for blocked routes, competing detail and hidden targets; identify unresolved runtime inspection or measured material/lighting cost before handoff.
5. Resolve or return unresolved upstream decisions.
6. Freeze the relevant visual specification before final production; an authorized bounded prototype may use a declared provisional visual brief and placeholders.

## Hard stop
“Show me what this environment should look like” without explicit production authorization produces a visual specification/reference brief, not a generated image.

## Return-upstream conditions
Undefined art style, missing level intent, contradictory world rules, or frozen upstream conflict.

## Exit conditions
The relevant environment specification can guide authorized slice assets without re-deciding layout or art direction. It supports G3 evidence without blocking pre-G3 production.

## QA evidence
Record source versions, visual-direction dependency, affected levels/biomes, open decisions, and production risks.

## Required references
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/visual-direction-protocol.md`

## Owner
This Skill (`level-art-direction`) is the primary owner for tasks inside its declared scope. It does not absorb upstream or downstream authority.

## Acceptance criteria
The specification is complete enough for downstream production without hidden creative decisions.
