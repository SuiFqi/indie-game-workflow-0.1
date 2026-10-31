---
name: game-qa
description: 游戏 QA：在任意阶段检查指定游戏产物或构建，以版本绑定的复现和复测证据报告结果；区分自检与独立审查，只路由修复，不改被审产物。
---

# Game QA


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Validate artifacts/builds against contracts, frozen decisions and Gate criteria under the recorded acceptance profile. Identify independent review versus producer self-check explicitly.

## Stage type
VALIDATION

## Owner
This skill owns decisions inside its scope and does not silently absorb upstream or downstream responsibilities.

## Inputs
Exact artifact/build and applicable criteria, project/Gate scope, source versions, environment and existing findings. Incomplete or STALE artifacts are valid review targets.

## Outputs
QA Record with reviewer/producer identity, artifact fingerprint, criterion coverage, expected/observed results, reproducible findings, retest status and remaining untested scope.

## Upstream
Any Production Owner

## Downstream
Game Project Core; responsible repair owner identified by the routing matrix

## Canonical artifact
QA Record

## Allowed transformations
Inspect and test; create or update the QA record. Preserve the reviewed artifact and route repairs to its owner.

## Non-responsibilities
- Do not repair or redesign the artifact under review.
- Do not present producer self-checks as independent review.
- Do not authorize creative decisions or waive missing evidence by writing PASS.

## Entry conditions
A reviewable target and requested question exist. No prior Gate or artifact approval is required to identify defects. Missing criteria/evidence are findings or INCONCLUSIVE, not reasons to conceal the review.

## Workflow

For a separately callable plan, smoke, regression, evidence, UI or actual-package review, select only the relevant method under `references/task-routing.md`. Keep this owner for broad/combined reviews; take the union of criteria and reuse current evidence in the same finding ledger. Changing task names does not establish reviewer independence.

Use `references/runtime-evidence.md` and optional `scripts/runtime_evidence.py` for actual runs and source/proof freshness checks; use `references/interaction-checks.md` only for relevant UI/input/numeric criteria. File presence, unchanged hashes or an identity stamp cannot replace required execution/inspection. A changed source or proof invalidates affected evidence before acceptance; preserve unrelated current coverage.
1. Identify target bytes/revision, producer, reviewer context/human, environment and acceptance scope. Declare self-check versus independent review honestly.
2. Prioritize mechanics, input, visual/audio feedback and platform checks by their failure likelihood and impact on the approved experience; include project-relevant accessibility barriers rather than an unrelated device checklist. Check forward/reverse approved requirement coverage and relevant state boundaries using `references/qa-protocol.md`; distinguish executable logic, perceptible feedback and observed player understanding. Retain stable finding IDs from the scoped ledger.
3. Execute available checks and inspect evidence. Record the starting state, exact reproduction actions, expected versus observed result, environment and PASS/FAIL/INCONCLUSIVE/NOT_RUN per criterion. For player tasks, preserve tester background and any prompting separately from observed actions; task completion after help cannot establish spontaneous understanding or enjoyment.
4. Route each defect with stable id, severity, evidence and smallest repair owner. Keep OPEN until version-bound retest evidence closes it.
5. Recheck the changed closure and necessary KEEP/boundary paths. Carry existing findings, prior evidence and contract identity through repairs and handoffs; assignment alone does not close an issue. A changed final package needs current package-level checks.
6. Report scope-limited acceptance or outstanding blockers; governance makes Gate decisions using this evidence.

## Exit conditions
The requested review has traceable results and coverage limits. Gate acceptance remains pending while review required by the recorded profile, execution evidence or blocker closure is absent. For a solo-local project, identified self-checks are permitted; they are never reported as independent review.

## QA evidence
Use templates/qa-record.md. Bind each finding and retest to exact artifact content and environment; record reviewer independence and evidence locations.

## Required references
- `references/godot-4.md` when setting up, implementing, importing, testing or exporting a Godot project
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/evidence-protocol.md` when validation evidence is recorded

## QA routing rule
QA does not fix the artifact. It routes each finding to the smallest responsible owner. A finding caused by missing upstream intent is RETURN_UPSTREAM, not a downstream patch.

## Return-upstream conditions
Route missing design intent to its owner; missing runtime access to the responsible executor/user; observed implementation defects to implementation. Continue reviewing accessible scope and report unknowns.

## Acceptance criteria
Another person can reproduce material findings and see which criteria were untested. PASS applies only to the declared verified scope; no blocking finding is closed without retest evidence.

## Task-relevant additions

- Read `references/playtest-protocol.md` when the task involves player observation or experience across runs/stages.
