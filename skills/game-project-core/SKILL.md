---
name: game-project-core
description: 游戏项目治理层（GOVERNANCE）：路由请求、裁决跨技能所有权冲突、维护阶段边界与规范源策略、生产计划和内容产能判断、开闭 Gate。当需要判定某个游戏问题归哪个 Owner、处理跨技能冲突、记录全项目决策时使用。不做任何领域生产。
---

# Game Project Core


## 内置方法

处理本技能相关问题时，直接应用 `references/applied-methods.md` 中的判断依据、操作与检查项；只读取当前任务需要的部分。内容随本技能安装，不依赖外部链接或父技能。保持下述现有工作步骤、项目决定和责任边界。

## Shared workflow protocol

Apply `references/core-workflow.md` for intent and authorization, and `references/skill-contract.md` for project records and handoffs. Read only task-relevant inputs. Skill-local templates are read-only sources; instantiate records inside the game project.

## Scope
Own project governance, routing, canonical-source policy, stage boundaries, gates, and cross-Skill constraints.

## Stage type
GOVERNANCE

## Owner
Project governance layer. It routes work but is not a catch-all production owner.

## Inputs
User/project decisions, applicable owner contracts, actual artifact index/manifests, Gate records and current evidence.

## Outputs
Project Governance Record, capability/owner map, routing or Gate decision and updated project index as needed; for sustained development, one current production plan with complete-game criteria, dependencies, effort ranges, actual progress and material risks.

## Upstream
User

## Downstream
All Owners

## Canonical artifact
Project Governance Record

## Allowed transformations
- Route work to the smallest responsible owner.
- Enforce stage boundaries and canonical-source rules.
- Open/close gates based on evidence.
- Record project-wide decisions.

## Non-responsibilities
- Do not design characters, levels, systems, or assets.
- Do not generate visual assets.
- Do not replace independent QA.

## Entry conditions
Available across all stages for routing, project record setup and governance; no prior Gate.

## Workflow
1. Identify the game project, requested output, existing authorization and current artifact index. Connect each current work item to an accepted goal, a concrete output and a checkable completion condition.
2. Route to the smallest owner and classify exploration, prototype, production, review or feedback. Apply only relevant prerequisites.
3. Resolve capability ownership using routing-matrix.md and record N/A decisions where appropriate.
4. Inspect milestone evidence and record PASS/HOLD/RETURN with accepted scope. Prioritize unresolved risks by their likely impact and likelihood in this game; expose critical untested behavior and open defects rather than letting an aggregate pass count hide them. Do not invent execution or independent review evidence.
5. On changes, use actual versioned dependencies and LOCK/TARGET diagnosis to bound repairs; preserve unrelated accepted work. Keep one integrator per target and route only the necessary owner decisions.
6. For sustained work or content expansion, maintain the task-sized plan under `references/production-planning.md`; domain owners provide effort/evidence. Estimate repeated content from a representative unit in the actual pipeline, separating one-time setup from repeated production, integration and rework. Keep unmeasured costs and uncertainty visible and revise the forecast from observed progress. Escalate material scope/resource trade-offs with concrete options while continuing unaffected work.
7. At a real context handoff, update the existing index Resume block with the accepted source identities, existing authorization, open issues and next action under `references/skill-contract.md`. Continue approved work without reopening decisions merely because context changed.

## Exit conditions
The next responsible owner and required handoff state are unambiguous.

Produces no Gate admission artifact; it maintains Gate integrity and routes Gate failures to the smallest responsible owner.

## QA evidence
Routing rationale, affected gate, canonical versions, and unresolved blockers.

## Required references
- `references/godot-4.md` when setting up, implementing, importing, testing or exporting a Godot project
- `references/skill-contract.md`
- `references/artifact-state.md`
- `references/qa-protocol.md` when QA evidence is required
- `references/gate-protocol.md` when crossing a gate
- `references/feedback-protocol.md` when processing feedback
- `references/routing-matrix.md`
- `references/change-impact.md`
- `references/experiment-protocol.md`

## Return-upstream conditions
Use `RETURN_UPSTREAM` when a required decision/specification is unresolved, contradictory, stale, or owned by another Skill. Do not resolve it implicitly.

## Acceptance criteria
The governance result routes the task to the correct owner without creating unauthorized project decisions.

## Task-relevant additions

- Read `references/production-planning.md` when the task involves sustained development, content expansion or complete-game scope.
