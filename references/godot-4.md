# Godot 4 Execution Profile

Load for a Godot project during setup, implementation, asset integration, QA or export. Use the project's chosen engine version and edition. Resolve a new project's engine choice from its requirements and available toolchain. A version mismatch does not authorize migration.

## Resolve the actual execution environment

Record in the existing project entry: execution computer/OS, project root containing `project.godot`, absolute editor executable, actual `--version` output, Standard or .NET edition, script language, renderer, target platform/architecture, and export preset/template status. The editing computer and execution computer may differ; local source review supplies no remote runtime evidence. Do not substitute this package's folder for the game project.

Read the project's existing language/configuration first. C# needs the .NET edition and an appropriate SDK; inspect the project's SDK/solution and actual build result. Standard-edition GDScript checks do not prove a C# project compiles. New examples may use GDScript as a provisional technical choice, not an irreversible language decision. See C# setup.

## Implementation and asset ownership

For graybox, reusable scene/asset integration, camera, animation, interactive preview or production feedback, load [Godot production passes](godot-production.md). Run only the requested pass within existing owner scope.

- System design supplies InputMap actions and expected state transitions; implementation binds actual scenes/nodes/signals/resources. Check relevant pause/process behavior, scene reload, repeated input and retry against those requirements. Preserve the existing architecture unless the task requires change.
- Treat `project.godot`, source scenes/resources/scripts, source assets and asset-side `.import` settings as project inputs. The generated `.godot/` import cache is not the source of truth. Access imported assets through Godot resource loading; raw data needs the appropriate file access and export inclusion. See import process.
- Preserve existing UID identities and script/shader `.uid` sidecars when moving source files; validate dependent references after moves. See the official UID workflow.
- Asset production records relevant dimensions/units/pivot/filtering, animation/collision and import choices; implementation checks the actual imported result. An import completing does not prove the intended in-game appearance or animation.
- Use `res://` for project resources and `user://` for persistent saves/settings. Isolate test save data so retry/migration tests cannot overwrite player progress. See data paths.

## Editable source and scene persistence

Follow the project's agreed editing and delivery needs. Save authored scenes as meaningful `.tscn` nodes, reusable subscenes and resources when appropriate; attach behavior scripts and expose useful tunable values. Procedural or runtime-generated structure may use editable generators and configuration instead. Do not impose a fixed Scene dock layout on every project.

For scenes that must persist, set the appropriate ownership and actually save them. Merely calling `add_child()` or assigning `owner` does not persist a file. Preserve subscene ownership boundaries. See Node ownership and PackedScene saving.

Reload the relevant source scenes or generator configuration and check required paths, scripts, resources and parameters. If visual editor inspection is part of the agreed criteria, inspect it with editor access or record that check as NOT_RUN. Deliver the correct entry point and distinguish authored structure from intentional runtime generation.

## Commands and evidence

For an optional bounded command wrapper, retained frame capture and source/proof fingerprints, read runtime-evidence.md. Use godot-topics.md only for a needed specialized topic. Preserve this execution profile and saved-scene requirements; the helpers do not change them.

These are Windows PowerShell examples, not commands already run. Replace the variables with the execution machine's real paths. On other operating systems use the equivalent shell invocation. Check that binary's `--help` because unknown flags can be silently ignored. See command-line reference.

```powershell
$godotExe = '<absolute Godot editor executable>'
$gameRoot = '<absolute game project directory>'
& $godotExe --version
& $godotExe --help
& $godotExe --headless --path $gameRoot --import
& $godotExe --headless --path $gameRoot --script res://tests/smoke.gd
& $godotExe --path $gameRoot
```

The smoke script is an example path: use an existing runner or create a bounded project test only when warranted. Record command, exit code, log, timeout and actual observations. A harness must report executed cases and terminate with a meaningful failure status; a zero exit or empty log alone is insufficient. Import, headless behavior and visible/audio inspection are distinct checks. `--check-only --script` parses a script, not the whole game. `--quit-after` counts iterations, not seconds, and is not a gameplay assertion.

## Export and exact-package QA

Build owner resolves the real preset in `export_presets.cfg`, matching engine export templates and platform prerequisites; credentials remain outside the source handoff. Check dynamic resources and raw data inclusion. A PCK alone is not a standalone playable build. See exporting projects.

For an authorized Windows target, after creating its output directory:

```powershell
$presetName = '<existing Windows export preset name>'
$packageFile = '<absolute output directory>/Game.exe'
& $godotExe --headless --path $gameRoot --export-release $presetName $packageFile
```

Use the requested platform's filename/layout. Inventory and hash all delivered files, including companion packs/libraries when applicable. QA launches that package on the target or stated representative machine and checks startup plus changed gameplay/resources. Reuse unaffected source evidence with a reason; do not substitute editor success for package execution.

## Handoff to another computer

Keep one compact section in the existing project index: source revision/hash, approved requirement scope, target engine/edition, project inputs, required tools/templates, commands with execution-machine placeholders, expected checks and open finding IDs. Transfer project inputs, import settings and UID sidecars; exclude reproducible caches and keep credentials out of the shared source. Exclude workflow records/build outputs from game import/export using a project-appropriate ignore/exclusion configuration.

The executing person/context returns actual version, command and exit/log evidence, observations, package identity and remaining failures. Until returned and checked, import/runtime/export/target-device criteria stay NOT_RUN. Missing tools route to the executor with concrete prerequisites; they do not block unrelated design work or create a new approval Gate. Headless checks cannot establish rendered readability, audible feedback or observed player understanding.

## Reproducible local handoff

When the requested complete-game delivery depends on another machine or has material undeclared-dependency risk, restore the declared source to a fresh location, regenerate imports and run/build using recorded engine, edition, plugins and export templates as applicable. Isolate saves and avoid importing workflow records as game content. Verify the agreed device/input scope under `qa-protocol.md`; record missing environments explicitly. The editable project and requested local playable form complete this workflow; no storefront action is implied.
