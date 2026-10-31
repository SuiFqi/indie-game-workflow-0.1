---
name: game-feedback-loop
description: 游戏反馈分析：把实际试玩观察或可复现制作失败转成有证据的局部修复提案；区分偏好和因果推断，重复验证后才提议修改已获授权的技能。
---

# Game Feedback Loop


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Convert verified playtest/production feedback into evidence-based owner-local fixes and, when justified, workflow improvements.

## Stage type
FEEDBACK

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Actual playtest/production observations or a reproducible failure, affected artifact/build versions, environment, user evaluation and existing findings. A previous PASS is not required.

## Outputs
Feedback Ledger and, when warranted, a bounded Change Proposal for the responsible owner; no automatic edit of reusable or external skills.

## Upstream
Game QA; User/player observations

## Downstream
Owning Skill; Game Project Core

## Canonical artifact
Feedback Ledger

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
A concrete observation, repeated issue or explicit request to analyze feedback exists. Missing evidence remains uncertainty and can lead to a small proposed test.

## Workflow
1. Bind observations to the exact build/task, conditions and source. Separate observed behavior, player/user preference and inference.
2. Classify the cause and check whether the current positive contract already covers it. Distinguish missing inputs/tools, execution omission, artifact defect, project choice, owner/workflow gap, validation error and variance; record a user-preferred version as the local target without universalizing every edit.
3. Locate the proposed cause at the rule, interacting-system or experienced-feedback layer, then trace the affected causal chain. State a counterexample and the smallest comparison or retest that could reject the explanation. Preserve assistance, prior familiarity and simultaneous changes as possible confounds; a preferred revision does not isolate the effect of every changed parameter.
4. Route the proposal to its actual owner, preserving accepted unrelated work.
5. Compare triggering-case and KEEP regression evidence. Use the feedback protocol to distinguish a demonstrated reusable contract defect from a broader preference needing independent recurring evidence. Apply reusable changes only within explicit maintenance authorization; otherwise keep the proposal local or provisional.

## Exit conditions
The next bounded repair/test or KEEP decision is evidence-linked; affected Gate evidence is identified when applicable.

## QA evidence
Provide artifact path/version, affected sections, upstream references, unresolved risks, and any assumptions.

## Required references
- `references/godot-production.md` when aligning Godot scene/camera/animation or interactive-draft revisions and runtime evidence
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/evidence-protocol.md` when validation evidence is recorded
- `references/experiment-protocol.md`

## Promotion rule

For authorized skill maintenance, separate structural/resource/package checks from real before/after task behavior. Use existing package tests when available; for installed-only review, inspect the changed instructions/resources and explicitly mark unavailable package tests NOT_RUN. New tools need executed failure and KEEP cases. Do not promote a textual score improvement into a gameplay or productivity claim.
Do not promote a one-off preference into a reusable skill rule. Promotion requires reproducible evidence, a clear owner, a minimal change, and regression against both the triggering case and a KEEP case.

## Return-upstream conditions
Use `RETURN_UPSTREAM` when a required decision/specification is unresolved, contradictory, stale, or owned by another Skill. Do not resolve it implicitly.

Return when:

- a required decision is undefined upstream;
- the requested change would alter a frozen upstream decision;
- contradictory inputs exist;
- implementation requires inventing design intent outside this owner's scope.

## Acceptance criteria
Findings cite concrete evidence against the applicable contract; unresolved objective blockers are explicit.
