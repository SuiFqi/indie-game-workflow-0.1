---
name: asset-production
description: 游戏资产生产：按已批准规格或获授权的有界原型简报制作视觉资产；明确要求且工具可用时按音频简报制作游戏音频。交付实际文件、技术属性和导入验证状态，不从风格咨询推断生成授权。
---

# Asset Production


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Produce game visual assets and, when explicitly scoped with an approved cue/production brief and suitable tools, game audio assets. Preserve approved identity and behavior; do not invent a new direction to solve a production limitation.

## Stage type
PRODUCTION

## Inputs
Relevant approved visual/character/environment/UI or audio cue specifications; authorized production or bounded prototype brief; required references and engine import constraints.

## Outputs
Actual assets and an Asset Set delivery record with ids, source specification versions, files/formats, import settings, usable provenance/permission information and inspection results. A requested brief remains labeled a brief, not completed assets.

## Upstream
Character Design; Level Art Direction; Level Design; Game System Design; Visual Style Direction

## Downstream
Game Implementation; Game QA

## Canonical artifact
Asset Set

## Production authorization
Use the existing user authorization for the bounded asset task. Confirm only consequential missing design choices or additional production outside that scope. Authorized prototypes may use declared placeholders; final assets consume approved relevant specifications.

## Allowed transformations
Translate approved design, or the provisional brief of an authorized experiment, into the requested format. Preserve the locked identity, behavior and technical constraints of that scope.

## Non-responsibilities
- Do not choose a new art style.
- Do not redesign a character/environment because production is difficult.
- Do not silently change frozen decisions.
- Do not declare independent QA PASS.

## Workflow
1. Identify the exact asset task, source versions, authorized variants and production tools.
2. Select supported output and interchange formats by the features the target needs: geometry, materials, rig, clips or audio playback. Verify any authoring-tool dependency required for import on the receiving machine. Specify applicable dimensions/units, transparency/pivot, texture/material conventions, collision, rig/animation, audio length/loop/loudness and resource budgets; a format that carries geometry need not preserve a rig or animation.
3. Produce the actual files; keep reference/concept images distinct from engine-ready sprites, models or audio. Record tool limitations and source/use permissions.
4. Inspect identity/readability and technical properties; test applicable scale, materials, rig and clips after target import, or explicitly hand those checks to implementation. For scoped audio, select format/import settings by duration, use and runtime cost, and listen for truncation, loop seams, distortion and the intended trigger result. A render, successful file write or completed import alone does not establish in-game suitability.
5. Deliver Asset Set paths and evidence; route integration and QA under the recorded acceptance profile for the applicable slice/content scope.

## Return-upstream conditions
Return consequential missing decisions, contradictory specifications or changes to locked intent. An authorized experiment may use declared provisional choices and placeholders without final-design confirmation.

## Exit conditions
The requested files and technical/provenance record exist; inspection and import status are explicit. Their evidence contributes to the relevant milestone rather than requiring it beforehand.

## QA evidence
Record asset version, source specifications, reference set, deviations, and production checks.

## Required references
- `references/godot-4.md` when setting up, implementing, importing, testing or exporting a Godot project
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/visual-direction-protocol.md`

## Owner
This Skill (`asset-production`) is the primary owner for tasks inside its declared scope. It does not absorb upstream or downstream authority.

## Entry conditions
The requested production/experiment has usable relevant inputs and authorization. Slice assets can be produced before G3; no unrelated character/environment specification is required.

## Acceptance criteria
The requested asset type is delivered with usable technical properties and approved intent; generation, inspection and engine-import claims match actual evidence.
