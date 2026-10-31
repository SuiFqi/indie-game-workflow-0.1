---
name: character-design
description: 游戏角色设计（DEFINITION）：拥有角色识别度、剪影、形状语言、比例、服装逻辑、行为语言、变体与动画可读性，规范产物为 Character Design Specification。当需要定义角色身份与可控变体时使用。只产出设计规格，不出图。
---

# Character Design


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own character identity, silhouette, shape language, proportions, costume logic, behavior language, variants, animation readability, and character asset specifications.

## Stage type
DEFINITION

## Inputs
Relevant Visual Direction, project/core requirements, applicable World Design and character-specific requirements. Formal production specifications use approved inputs; exploratory alternatives label provisional choices.

## Outputs
Character Design Specification containing identity, silhouette, proportions, shape language, palette/material direction, costume, expression/behavior language, movement readability, variants, references, and asset requirements.

## Upstream
Visual Style Direction; Game World Design; Game Core Design

## Downstream
Asset Production; Game Implementation

## Canonical artifact
Character Design Specification

## Allowed transformations
Clarify, structure, and develop character decisions inside scope while preserving confirmed visual direction.

## Non-responsibilities
- Do not choose the project-wide art style when unresolved; RETURN_UPSTREAM.
- Do not generate or render final character images unless the request explicitly enters Asset Production.
- Do not redesign gameplay systems.
- Do not perform independent QA.

## Entry conditions
Formal character definition needs relevant approved direction and world/core constraints. Explicit exploration accepts provisional context and labels it; no Gate is required just to explore. Projects without characters skip this owner.

## Workflow
1. Parse character function and visual goals.
2. Apply confirmed visual direction for formal specifications; label candidate directions in exploration.
3. Identify what players must recognize at the target camera distance: identity, orientation, role and important actions. Define silhouette, proportions and costume before surface detail; specify outline and grayscale comparisons under representative framing and lighting.
4. Define variants only where they serve gameplay/world differentiation, preserving the features needed for recognition in motion. Treat shape, color and personality associations as project choices, and verify material anatomical or cultural assumptions against suitable references.
5. Align action cues and visual emphasis with actual capability, hit range and gameplay importance. Specify representative action/state checks; a concept image alone cannot establish combat readability.
6. Confirm unresolved choices.
7. Freeze the relevant specification before final production. An explicitly authorized experimental sample may use its scoped provisional brief.

## Hard stop
A request such as “design a cat” or “what should the character look like?” produces design direction/specification, not an image.

## Return-upstream conditions
For a formal production handoff, return undefined required style, contradictory applicable world rules or a change to locked upstream intent. Exploration may compare provisional choices without treating them as approved.

## Exit conditions
The scoped character specification is usable by production, with identity, variants and animation/readability constraints and unresolved choices explicit. It supports slice acceptance, not a prerequisite to permit experimentation.

## QA evidence
Record canonical version, visual-direction reference, changed sections, open decisions, and known risks.

## Required references
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/visual-direction-protocol.md`

## Owner
This Skill (`character-design`) is the primary owner for tasks inside its declared scope. It does not absorb upstream or downstream authority.

## Acceptance criteria
The specification is complete enough for downstream production without hidden creative decisions.
