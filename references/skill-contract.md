# Skill Contract v5.5

Each owner declares scope, stage, inputs/outputs, canonical artifact, allowed transformations, boundaries, entry/workflow/exit, return conditions, acceptance and evidence. Sections may be concise; useful domain criteria matter more than a fixed number of headings.

## Project records and templates

`templates/` beside an installed SKILL.md is that skill's read-only bundled template directory. In the source package it is also available at the package root. Resolve from the skill/package location, never from an unrelated current working directory. Root resources are maintained once; bundled copies are refreshed with the package sync tool.

Copy/adapt a template into the GAME project, never fill the distributed template itself:

- Canonical design/decision records: `outputs/workflow/records/<artifact-id>/<version>.md`.
- Version metadata normally lives in `outputs/workflow/artifacts/<artifact-id>/<version>.yaml`. A small task may embed the same identity/state/dependency/evidence metadata in its combined delivery record; the current index must link its exact metadata section.
- Current index: `outputs/workflow/index.md`, linking accepted versions and any active candidate separately.
- QA: `outputs/workflow/qa/<artifact-id>/<version>-<review-id>.md`.
- Gates: `outputs/workflow/gates/<gate>-<revision>.md`.
- Runnable source/assets: normal engine project directories. Package outputs: `outputs/builds/<build-id>/`. Manifests point to actual files, content hashes or resolvable source revisions.

Use filesystem-safe stable ids. Reuse the established project layout when it supplies equivalent unambiguous locations. The current index locates every artifact's authoritative version metadata, whether YAML or a combined record, so impact analysis cannot lose small-task outputs. Small tasks still identify actual output, source versions, acceptance and evidence. Installation alone creates no game-project records.

| Artifact | Template |
| --- | --- |
| Project Definition, Core Design, Visual Direction Decision Record | templates/decision-record.md |
| System Design, World Design, Level Design, Character Design Specification, Level Art Direction Specification | templates/design-spec.md |
| Production authorization/request | templates/production-request.md |
| Asset Set, Playable Build, Local Game Delivery (project and requested package) | templates/production-delivery.md |
| QA Record | templates/qa-record.md |
| Feedback Ledger | templates/feedback-ledger.md |
| Project Governance Record or change proposal (scope/routing decisions) | templates/change-record.md |
| Project entry | templates/project-AGENTS.md |
| Gate decision | templates/gate-record.md |
| Capability experiment | templates/experiment-record.md |
| Artifact/version metadata | templates/artifact-manifest.yaml |

The production request describes intended work; the delivery record points to what was actually produced. Neither substitutes for required executable source, assets or build bytes. Keep source/data/assets free of workflow approval questions, QA verdict prose and resume instructions; place those in the existing project records.

Formal requirement coverage uses the accepted requirement id/version, its functional/experience invariant, actual carrier and criterion-bound evidence or approved disposition. Keep it in the design/delivery/QA record already needed for the task; small tasks can use a short checklist. Do not require a separate traceability file or an id for every line of code.

## Handoff and blockers

This is the base handoff contract: artifact id/version/path, source scope and requirement coverage, actual result and states, criterion-bound evidence, next owner and unresolved risks. Gate or LIMITED handoffs additionally identify the applicable Gate/profile, missing criteria, evidence owner and exact next action; omit inapplicable fields rather than inventing a Gate for a small pass. A pass can complete with a useful diagnosis while a Gate remains HOLD; do not present this as production acceptance.

A blocker names the owner, specific missing decision/evidence, affected work and minimum resolution. Preserve existing authorization for unaffected work. Feedback proposes repairs to their owners rather than gaining write access to any skill it names.

## Compact resume block

At a real context handoff, update one Resume section in the current project index: project path and workflow/owner contract version; current goal and non-goals; current accepted requirement/artifact paths and versions/content identities; active candidate separately; locked intent and existing authorization; open finding IDs with owner, repair boundary and evidence/ledger location; only the files needed next; next concrete action and remaining user decision, if any. Link existing records instead of copying their full text.

The next context verifies these versions and continues. A fingerprint/scope mismatch invalidates only affected evidence. An unchanged approved decision is not reopened merely because the conversation changed; historical briefs are read only when needed for the explicit task. A new-window suggestion is optional, not another Gate or permission request.

## Routing versus dependency

Skill Upstream/Downstream lists name likely owners; conditional edges and absent project features are resolved at task routing. They are not an artifact DAG and need not enumerate every consumer. Governance arbitrates ambiguity. Actual data dependencies and change propagation use artifact manifests, as specified in `change-impact.md`.

## Optional task-sized planning and observation

For sustained development, use `templates/production-plan.md` in the current index or link one authoritative plan. For an actual gameplay observation, use `templates/playtest-record.md` in the existing core/QA record. These are alternatives to extra standalone records, not mandatory files for a small repair. Read `production-planning.md` and `playtest-protocol.md` only when applicable. The capability experiment template remains for testing workflow/skill capability, not a substitute for player observations.

## Artifact and handoff identities

`Playable Build` is owned by `godot-game-production` for Godot or `game-implementation` for another engine. Its actual form and validation are explicit; source-only files may retain that intended type with runtime NOT_RUN. `QA Record` is owned by game-qa and references the exact reviewed artifact, not an inferred filename. `Local Game Delivery` is owned by game-build-delivery and references actual source and any requested package, review evidence and handoff_status. Governance records Gate decisions under the selected profile. Records may remain combined for a small task, but these responsibilities and identities stay explicit.
