# Core Workflow Protocol v5.7.3

## Execution map

This is the shared entry protocol and navigation map. Domain owners produce the actual artifacts; the linked protocols own detailed acceptance rules. Read the package version from the skill-local `references/workflow-manifest.yaml`, generated from the package root manifest by `tools/sync_resources.py`. Older unchanged reference headings denote that document's revision, not an older active workflow.

1. Governance/init establishes current scope, complete-game criteria, project index and acceptance profile. For sustained work, maintain one plan under `production-planning.md` (G0).
2. Core design defines a falsifiable gameplay hypothesis; the engine owner implements the authorized bounded prototype. Record real observations under `playtest-protocol.md` (G1).
3. System, level and applicable visual/world/character owners define only necessary specifications (G2).
4. The engine owner integrates assets and the playable slice; QA evaluates the exact version. Add capacity evidence before repeated content expansion (G3), then build and check the agreed content (G4).
5. Validate the complete scoped game and applicable full-run experience (G5); hand off editable source and the agreed local playable form (G6). Local delivery does not require a store or an installer.

G0-G6 are evidence milestones, not prerequisites for the work needed to collect that evidence. Read `gate-protocol.md` when deciding a milestone or handling missing evidence. Record a limited handoff rather than withholding existing authorized work while a Gate is pending.

| Task | Owner / protocol to read |
| --- | --- |
| Godot source/project production | `godot-game-production`, its `godot-4.md` and task-relevant `godot-production.md` |
| Other-engine source production | `game-implementation` |
| Sustained plan or content capacity | `game-project-core`, `production-planning.md` |
| Player observation or long-span experience | `game-core-design` with relevant design owners, `playtest-protocol.md` |
| Test/review and evidence | `game-qa`, `qa-protocol.md`, `evidence-protocol.md` |
| Final or limited local handoff | `game-build-delivery`, `gate-protocol.md` |

Both engine owners produce the canonical `Playable Build` artifact type; Godot's form is the editable project/scenes and available runnable result. QA produces a `QA Record` referencing that exact artifact. Delivery produces `Local Game Delivery` referencing accepted or explicitly provisional source and its review limits. These types do not imply that execution or approval has occurred.

## Intent and authority

Route by the requested result: explore/recommend -> options; define/design -> specification; implement/build/generate -> bounded production; check/test -> validation; analyze repeated feedback -> diagnosis and proposal. Existing authorization persists through routine dependent work. Changes to approved creative intent return to its owner; ordinary technical choices inside the accepted scope belong to implementation.

Use the current explicit user decision and project authority, then the indexed accepted artifact for the exact scope, then its owning skill contract. An older brief, candidate, summary or historical evidence does not silently overrule the accepted revision. Record an explicit user change as a bounded new decision; an unresolved material conflict is a question, not permission to select whichever version is convenient. Historical-source audits remain separate from implementing an approved revision.

Separate exploration, experiments, and production:
- Exploration may use partial project context; state uncertainty and stop at a useful answer.
- An authorized experiment needs a hypothesis, bounded task, temporary choices, observation criteria and real output. It may use placeholders before formal Gates pass.
- Production uses relevant approved specifications, applicable references, an explicit output, existing authorization and current dependencies. Unrelated documents are not prerequisites.

## Experience and coverage

Core design owns the intended player experience: what the player perceives, can choose/do, what changes, and how they can perceive that consequence. Approved CORE requirements carry that promise; SUPPORT requirements make it usable; OPTIONAL ideas remain outside committed scope until accepted. These priorities guide trade-offs, not a mandatory fixed feature count.

At a handoff, trace every approved scoped requirement to its actual carrier and appropriate check. Trace material output behavior back to an approved requirement or an authorized implementation detail. Reuse stable existing requirement labels, or assign scoped ids when otherwise ambiguous. Missing behavior, an approved omission and an unexecuted test are different facts. Several code/assets can serve one requirement. Trigger counts, order and simultaneity come from the game's own behavior specification.

## Work, integration and evidence

Named task entries are optional methods under existing owners; see task-routing.md only when selecting/directly invoking one. They do not add owners, agents, approval rounds or prerequisite documents. Keep one integrator/ledger and reuse current overlapping evidence. Direct standalone task use does not require an extra invocation of the parent skill.

Use only the necessary stages: understand -> decide/define -> execute -> check -> deliver -> learn. Gate acceptance does not prevent the work needed to supply its evidence. Relevant milestone criteria live in `gate-protocol.md`.

For each target artifact, one owner integrates changes. Other owners provide scoped decisions/requests against the same accepted baseline. Consult them in dependency order (behavior/state before readability/asset details before integration checks) only where applicable, normally sequentially in the active context. A useful already-closed decision is reused while its scope/content identity remains unchanged; separate agents or every owner are not mandatory. A different source revision invalidates only the affected decision/evidence. Record real reviewer identities for independent review.

Use the base handoff and its applicable Gate/LIMITED additions in `skill-contract.md`. A complete review bundle includes the accepted requirements and companion artifacts needed for the claimed coverage, not just a build file or filename. Missing runtime/companion evidence narrows the conclusion rather than becoming invented PASS.

## Bounded system work

For a new system or a material system change, scale coordination to the task:

- Begin with a compact outline of the player problem, intended behavior, core rule/resource flow and affected scope. Reuse current decisions. Resolve investment-changing gameplay, interaction or technical uncertainty with the relevant owner and the smallest useful experiment before detailed production; routine proven changes need no new prototype.
- When a visual, layout or spatial decision cannot be judged reliably from its current evidence, use `visual-direction-protocol.md` to choose the smallest useful reference, diagram, sample or in-game comparison. Do not require a complete art package before a gameplay experiment.
- Check design coherence and downstream readiness as separate questions, not mandatory separate meetings. Before handoff, implementation, resource and QA owners involved in the task must be able to identify their work, dependencies, expected output and acceptance scenarios without inventing design intent. Raise uncertain feasibility earlier rather than waiting for a complete specification.
- Once shared behavior, interfaces and resource specifications are stable enough, independent production tasks may proceed in parallel against the same source version. Prepare applicable test scenarios alongside implementation, not only after integration. This is task scheduling, not a requirement to launch agents or every owner.
- Use temporary data/resources to exercise the integration chain when appropriate. Replacing them with final content requires checking the affected in-game behavior, timing and presentation; a completed file or earlier placeholder check does not establish the final integrated result.

Keep these checks in existing task/design records; a small repair may combine them. Use the existing change-impact and playtest protocols for scoped retests and goal evaluation. This adds no Gate, owner or prerequisite document.

For a learner, explain only the concept needed for the current task: why it matters, what the user decides, what the AI executes and the checkable result. Attach learning to actual work; do not require a course before development or repeat settled choices. Ordinary technical details within accepted intent remain the implementer's responsibility.

## Versions, budgets and repair

Use `artifact-state.md` for approval, freshness and validation; derivation is a dependency relationship. Actual versioned artifact dependencies govern changes, not skill routing. Follow `change-impact.md` before expanding a repair.

Project-defined time, memory, frame-time, size or production constraints are measured limits with an environment, not fill quotas. Preserve approved player choices, consequences and readable feedback when optimizing. First remove measured redundant cost within owner authority; if the essential behavior still exceeds the constraint, quantify the gap and return a concrete scope/quality/platform trade-off. Do not silently remove CORE behavior or claim unmeasured performance.

## Review and learning

Use execution, visual, user-confirmation or static evidence appropriate to the criterion. A producer self-check is not independent PASS. `qa-protocol.md` maintains finding continuity and separates executable correctness, perceptible feedback and observed player understanding. QA may inspect incomplete/stale artifacts without approving production use.

Keep production content usable: game source/data/assets contain their own functional content; review findings, approval discussion and resume prompts live in project records. A small task can combine records under `skill-contract.md`; avoid adding a file or gate merely to record a check.

A one-off preference stays local. Feedback diagnoses the cause, scope and minimum change under `feedback-protocol.md`; broader capability claims use the experiment protocol. No other personal or production workflow is a runtime dependency of this package.
