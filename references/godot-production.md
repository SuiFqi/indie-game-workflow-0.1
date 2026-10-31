# Godot Production Passes

Load only for Godot graybox, scene/asset integration, camera, animation, interactive preview, or production-feedback work. Apply the saved-scene and environment contract in `godot-4.md`. `godot-game-production` owns technical execution of these task-sized passes. Other owners supply decisions/assets or review evidence; the passes add no approval stages.

## Choose the smallest pass

| Requested result | Existing owner and output | What establishes usefulness |
| --- | --- | --- |
| Reference-based level or graybox | level-design supplies routes/metrics; godot-game-production builds saved scenes; asset-production supplies requested source assets | Required routes, openings, contacts and camera clearance work with the actual controller |
| Reusable actor or interactable | character/system design supplies requirements; asset-production supplies art/animation; godot-game-production integrates a reusable scene | Instances preserve shared source identity while state stays independent where required |
| Gameplay camera or approved cinematic | system/level design owns behavior and control rules; godot-game-production owns camera rig and transitions | Target visibility, relevant occlusion, restart/teleport and control handback work |
| Character or object motion | asset-production creates external source clips; godot-game-production imports them, authors native property tracks and binds playback to approved state and physics | Transitions, interruption, contacts and visible consequences match the gameplay rule |
| Reviewable interactive draft | godot-game-production supplies runnable source and opening/input instructions; QA reviews scoped criteria | Actual input, consequence, feedback and retry are demonstrated on the stated version |
| Before/after production feedback | game-feedback-loop updates the existing project ledger | Same reproduction context, exact changed behavior, result and regressions are traceable |

Preserve accepted intent, dimensions, routes, input semantics, state outcomes, asset identity and relevant performance constraints. Keep a recoverable accepted revision. A scene, camera or animation repair changes only its necessary dependency closure.

## Build space before dressing

Use approved measurements first, then reliable calibrated views, then provisional relative proportions. A concept image alone does not establish absolute dimensions. Record the project's unit/axis convention; in 2D use the project's pixel/world scale, not a compulsory human-meter convention.

Build the required bounds, traversable surfaces, openings, obstacles and interaction anchors before decorative detail. Use an actual gameplay-size proxy and collision shapes to test reach, clearance, turning, landing or other required actions. Separate visual geometry from physics/contact geometry where their roles differ. Inspect both a useful diagnostic view and the actual gameplay view when available; a reference-camera match cannot establish playability. Keep unknown scale provisional rather than distorting geometry or camera to hide the conflict.

## Reuse sources and expose controls

Search the existing project and authorized libraries before creating another controller, actor, prop, camera rig or motion clip. Select compatible resources by source path, rig/scale, purpose and version; availability in a source asset library does not prove Godot compatibility or redistribution permission. Import only the chosen assets. Preserve existing project controllers instead of replacing them with a generic template.

Use a saved wrapper or inherited scene for gameplay additions around imported models, with explicit collision, script and camera ownership. Keep import settings and required overrides reproducible; verify relevant overrides after source reimport. Do not treat generated import cache edits as authored source. See 3D import configuration.

Keep shared art/animations shared when intended, but verify per-instance gameplay state and mutable resources do not leak between actors. A proxy is replaceable art with stable gameplay interfaces: replacing the visual should preserve controller, collision, interaction identity and accepted dimensions. Use relevant Inspector exports and named child nodes to expose tuning; the editable-scene contract remains in `godot-4.md`.

For systems with repeated tuning or content reuse, identify one authoritative source for adjustable values, separate from rule code, presentation assets and workflow records. System design supplies meaning/units/constraints; implementation chooses existing Inspector properties, engine resources or another minimal configuration form. Demonstrate a relevant value change taking effect without editing rules or leaking to unrelated instances. Do not extract every one-off constant or build a generic configuration platform for a small prototype.

## Camera follows the player's task

Determine whether the camera is fixed, following, player-controlled or part of a scoped cinematic. Reuse the project's rig. Choose `Camera2D` or `Camera3D` as appropriate; a third-person 3D collision arm may use `SpringArm3D` when that fits the project. See third-person camera.

Check only relevant cases: visibility during movement/turns, walls and occlusion, bounds/zoom, smoothing after respawn or teleport, target switches and shake limits. Review at the actual viewport/aspect and input device. For a cinematic, preserve accepted camera/event timing and define input lock, skip, interruption and control restoration where required. Gameplay camera smoothing must not conceal delayed input feedback; a cinematic preview alone does not establish gameplay-camera quality.

## Minimum readable motion, then bounded refinement

First show the trigger, action/contact and outcome clearly. Select existing clips before hand-authoring them. For editable property or clip timing use `AnimationPlayer`; use `AnimationTree` only when blending or transition complexity needs it. It uses animations from `AnimationPlayer`, rather than replacing the source clips. When a tree controls playback, drive its parameters instead of competing direct playback commands. See animation control.

Declare what owns world movement: controller/physics or explicitly consumed root motion. Prevent doubled displacement and animation/physics competition. Bind damage, collection and other consequences to the accepted gameplay rules, not merely to a good-looking pose. Check start/stop, state transition, relevant interruption, looping and restart; retained animation state must not undo the reset. Verify contacts and actual speed before polishing secondary motion.

Refine gait, weight, foot contacts, camera shake or secondary motion when requested, when required by accepted quality criteria, or when rough motion prevents judging gameplay. Simplify the smallest faulty layer; do not use effects to mask broken collisions, missing input response or incorrect state transitions. A 2D puzzle needs no humanoid rig or locomotion pass.

## Review the real draft and close the loop

Deliver a saved editable project with the scene to open, controls, expected short task and concrete tested/untested boundaries. Prefer a lightweight runnable graybox for an early gameplay question. When visual behavior is in scope and capture/inspection is available, include a short actual runtime capture or representative views at the project's viewport size; inspect the delivered media, not just the source. Captures supplement interaction and source checks. Separate input/physics execution, animation sampling, rendered inspection and human playtest evidence. Headless success is not a visual or enjoyment verdict.

Keep diagnostic drawings, collision/path displays, node labels and developer controls behind an explicit development setting, off in the agreed player-facing configuration. Preserve any such visuals that are intentional approved gameplay. Apply the player-view check in `qa-protocol.md`; an orderly saved node tree does not establish a finished player view.

For a revision, attach evidence to the existing finding/feedback entry: before/after project or build identity, scene/node/resource locator, starting state and input sequence (seed/device where relevant), exact change, expected/observed result and affected KEEP cases. Accept incomplete feedback with missing evidence explicit; group repeated repairs of the same scenario as one evidence situation. Route repair to the existing owner and use `feedback-protocol.md` for promotion. Keep raw scenes/captures in the game project, linking them from the existing ledger; do not add a parallel central ledger.
