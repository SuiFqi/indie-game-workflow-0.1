# Game Routing Matrix v5.6

Route by the user's requested result; only applicable owners run. Exploration/review need no formal Gate. A compound authorized task may continue through several owners while preserving their decision boundaries.

For an optional bounded production/validation method or a direct task-entry request, read task-routing.md and the needed entry in task-catalog.json. Task methods retain their existing owner and ledger. A small task may stay directly with its owner; the task catalog is not a mandatory pipeline.

| Requested result | Primary owner |
| --- | --- |
| Project scope/resources/platform/required capabilities | game-project-init |
| Which owner, existing project entry, milestone decision, change impact | game-project-core |
| Core loop, player decisions, prototype hypothesis/observation | game-core-design |
| System rules, state/data, input/menu/pause/save behavior, feedback cue requirements | game-system-design |
| Play-relevant world/region/content logic | game-world-design, only if applicable |
| Routes, teaching/challenge, movement/space metrics and graybox brief | level-design |
| Game visual alternatives and selected shared visual principles | visual-style-direction |
| Character identity, silhouette, variants, animation readability | character-design, only if applicable |
| Environment visual hierarchy/material/light/navigation cues | level-art-direction, only if applicable |
| Authorized visual or specified game audio assets | asset-production |
| Engine-unspecified intake or non-Godot prototype, integration, runtime fixes | game-implementation |
| Godot editable scenes, graybox, actor/prop integration, camera, animation, interactive prototype or runtime repair | godot-game-production |
| Review or test at any stage, including incomplete/stale work | game-qa |
| Local editable/playable handoff or requested target-platform package | game-build-delivery |
| Analyze observations/repeated failures; propose bounded repairs | game-feedback-loop |

## Capability ownership

Within the capability rows below, implementation means `godot-game-production` for Godot and `game-implementation` for other engines. Design, asset production, QA under the recorded acceptance profile, feedback and final build owners keep their scopes; the Godot production owner does not add an approval stage.

At project setup record required/deferred/N/A and the responsible owner for each relevant capability:
Initialization establishes this map; governance maintains the same indexed record afterward. They do not create competing current maps.
- UI/input/accessibility: system design defines interaction/layout requirements; visual direction supplies approved visual principles; asset production creates authorized UI assets; implementation integrates; QA checks navigation/readability/input/accessibility criteria.
- Pause, save/load, progression: system design owns semantics; implementation owns technical storage/integration; QA checks scoped transitions and recovery.
- Audio/VFX: core/system design defines information, triggers and priorities; visual direction supplies VFX language; the user/project approves any unresolved sound/music direction. Asset production executes approved briefs when tools are available, or governance records an external supplier and required deliverables. Implementation integrates and QA checks runtime behavior.
- Performance/platform: project init sets target constraints; implementation measures relevant runtime budgets; build delivery owns package configuration; QA verifies relevant target behavior under the recorded acceptance profile and labels review identity honestly.
- Networked play, localization or platform-specific requirements apply only when the project scope includes them. Record an explicit owner/external handoff and acceptance rather than inventing an available specialist.

No missing optional world/character/UI/VFX skill should force a new reusable skill into the workflow. Routing hints are not artifact dependencies; record actual consumed artifact versions in project manifests.

## Complete-game planning and observation

- Production plan, content expansion feasibility and material resource risks: `game-project-core` or its named project lead maintains the plan; domain owners supply estimates and execute tasks. Read `production-planning.md`.
- Gameplay observation: `game-core-design` owns questions and interpretation, system/level owners supply relevant criteria, real players/executors provide observations and `game-qa` checks evidence. Read `playtest-protocol.md`.
- Local delivery: implementation owns editable source, `game-build-delivery` owns requested packaging/handoff and `game-qa` verifies the promised target/input scope. Storefronts, marketing and public release are outside this workflow.
