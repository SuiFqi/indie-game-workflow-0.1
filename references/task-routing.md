# Optional task entries under existing owners

This protocol applies when an owner selects a named task method or the user directly invokes one. The package keeps 15 responsibility owners; task entries add smaller execution/validation methods, not owners, Gates, mandatory agents or approval rounds. Their ownership registry is `references/task-catalog.json`.

## Select the requested result

Use the user's requested operation first:
- Build/repair approved Godot source -> the matching production task under godot-game-production.
- Review/test -> a validation task under game-qa; it preserves reviewed source.
- Plan tests -> game-test-plan; it does not run tests or claim runtime PASS.
- Build/export a delivery -> game-build-delivery, not game-package-check. Checking the actual delivered form is QA.
- Design decisions, missing approved intent or cross-owner changes stay with the original design/governance owner.

| Requested bounded result | Task entry |
| --- | --- |
| Build traversable scene/collision blockout | godot-scene-blockout |
| Integrate an existing actor or interactable | godot-actor-integration |
| Implement/fix approved camera behavior | godot-camera-pass |
| Integrate/fix native animation playback and state binding | godot-animation-pass |
| Implement/fix approved screen, focus or input binding | godot-ui-implementation |
| Write the scoped test/coverage plan | game-test-plan |
| Execute startup and shortest critical-path smoke | game-smoke-check |
| Retest the defect plus relevant KEEP/boundary cases | game-regression-check |
| Review source/proof freshness, origin and claim coverage | game-evidence-check |
| Review UI flow, input, focus and rendered readability | game-ui-review |
| Test the actual agreed editable/project or exported delivery | game-package-check |

A small change may run directly in its owner with no task entry. A large request can select only relevant tasks; do not load the whole catalog's skill bodies or execute the list as a pipeline. A named direct task does not need the parent skill installed or a separate parent invocation: its bundled core/QA/Godot references and own method are sufficient for the bounded task. The parent remains the responsibility identity, not an execution prerequisite.

## Keep work and evidence continuous

Before work, state the exact target/version, requested result, applicable constraints and prior evidence. Read only relevant project instructions/records and reference sections. Existing authorization continues; ask only for a material unresolved decision or an action outside its scope.

For a target, keep one technical integrator. Multiple task methods in one context do not create multiple writers; consultation does not grant another context permission to edit that target. Task names do not authorize spawning agents. If a separate reviewer is actually used, record its identity and input scope; changing skills within the same producer context is still self-check.

Use the existing artifact/ledger: production contributes to the owning Playable Build; validation/planning contributes to the owning QA Record. Do not create a second canonical build/QA record, another defect numbering sequence or a report hierarchy per task. Small outputs may be a section or concise handoff. Task completion is not owner-scope completion or a Gate decision.

Take the union of selected criteria and source dependencies. Reuse current scope-bound evidence across smoke, UI, regression and package checks instead of duplicating runs. Missing execution, visual/audio access or player observation remains NOT_RUN/INCONCLUSIVE at its actual level. Do not call an existing unchanged result PASS for new bytes. Apply evidence-protocol.md and runtime-evidence.md only where relevant.

A QA method may create records or an isolated diagnostic harness in the agreed evidence directory. It does not fix the game or install a new runtime dependency. If no usable execution path exists, name the missing piece and route its implementation; do not fill a verdict from source reading. A later authorized repair goes to the production owner, with the same finding ID and baseline.

## Shared methods and standalone use

Owner-level authority, authorization, states, dependency changes, review identity and local delivery semantics remain in core-workflow.md, skill-contract.md, artifact-state.md, change-impact.md and qa-protocol.md. Read only needed portions; a method does not override them.

Task entries receive synchronized local copies of shared references/templates, so installed standalone use has no dependency on the extracted package or another installed skill. The 15 owner contracts retain responsibility for their domains. Verify uncovered or version-specific technical facts against the relevant authoritative documentation.

For maintenance, edit the root shared sources and task SKILL.md, then synchronize and test. Keep registry owner/intent and frontmatter metadata consistent. Renamed/removed tasks require an explicit migration review: the installer does not delete names absent from the new package. No optional task introduces an automatic cross-project upgrade.

