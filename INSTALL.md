# Installation and project setup — 0.1

Requires Python 3.10+; no network or third-party modules are required for installation. The package has 15 owners and 11 optional task entries; default installation installs all 26. This compact package stores shared references and templates once. **Use the installer; do not copy compact `skills/` directories directly.** Each installed skill receives a complete, independent resource copy.

From the extracted package root:

```text
python tools/install_skills.py --target <skills-directory>
```

To install one complete skill:

```text
python tools/install_skills.py --target <skills-directory> --skill godot-game-production
```

Name conflicts are refused before changes. For a clean upgrade, validate the package first, move only matching old game skill folders to a backup outside the skills discovery root, then run the installer without `--replace`. Do not merge files into old directories. Preserve unrelated skills. Backups belong to the destination computer and are not included in the ZIP.

The optional `--replace` flag also replaces whole directories with retained backups; it never merges them. Use only when intentionally requesting that mode. The installer prints a transaction directory outside the discovery root containing `transaction.jsonl`, any replaced folders, and a destination-generated `install-manifest.json` with installed file hashes. These local records contain destination paths; portable `package-manifest.json` contains relative paths only and covers every packaged file except itself. Hashes detect corruption, not publisher authenticity.

The batch is staged and verified before existing targets move. Ordinary commit failures trigger rollback. If rollback fails or the process/machine stops abruptly, retain the printed transaction directory and compare its last complete journal record with backup, staged and target folders before restoring. Do not delete it or blindly rerun. Avoid concurrent installers or edits. Linked skill files/directories and overlapping source/target locations are rejected. On Windows, newly installed folders inherit access permissions from the selected target directory via icacls; private staging permissions must not prevent normal skill discovery. Existing target-root and unrelated skill permissions are not changed. Permission setup failure triggers the same rollback.

## Verification

```text
python -m unittest discover -s tests -v
```

Tests exercise installation, compact expansion, standalone reuse, conflicts, rollback, synchronization and release verification. Windows junction/DACL checks require Windows PowerShell and access to their test directories; missing Windows PowerShell is explicitly skipped. A skip is not validation of that environment. Python 3.10+ compatibility code is not a claim that every interpreter/platform has been tested.

## Maintenance and release

Work on a retained copy. Update canonical references/templates, skill content and the root workflow-manifest.yaml when making an authorized revision, then run from that working package root:

```text
python -B tools/sync_resources.py
python -B -m unittest discover -s tests -v
python -B tools/build_release.py --output ../game-skills-new-version.zip
python -B tools/build_release.py --verify ../game-skills-new-version.zip
```

Choose a new actual output filename outside the source package; existing ZIP paths are refused, so there is no need to delete an older release. Synchronization expands shared copies and derives the standalone workflow identity from the root manifest. Tests check metadata against canonical sources, not against unedited historical release bytes.

Building writes a fresh compact ZIP and its package-manifest, omits identical shared copies and verifies the resulting inventory/hashes. `--verify` checks an existing ZIP without modifying it. After editing/expanding a previously extracted package, its old disk manifest remains historical; distribute the newly built ZIP rather than that working directory. Restore the new ZIP in an isolated location and check its intended install before updating active skills. Integrity hashes detect changes, not publisher identity.

Transaction directories intentionally retain journals and old folders. Keep them until installation and needed rollback are settled; do not automatically delete backups or bypass ACL setup. A failed fresh install can leave an empty target directory; it does not contain an accepted installation. Diagnose RECOVERY_REQUIRED before retrying or cleaning anything.

## Runtime tools after installation

The canonical `tools/runtime_evidence.py` is synchronized into `scripts/runtime_evidence.py` for godot-game-production, game-implementation, game-qa, game-build-delivery and task entries marked runtime_tool in task-catalog.json. These copies ship with standalone skills; no dependency on the extracted package remains. Maintain the canonical helper and run synchronization before testing/building. A test-plan-only entry does not need the runtime helper.

To install a task by itself, use the same installer with `--skill game-ui-review` or another exact task name. It includes the shared contract and can run its bounded method without installing the parent owner. Cataloged SKILL.md metadata uses one top-level `metadata:` block, two-space direct plain keys, and plain or single/double-quoted lowercase name values for `role` and `owner` (optional trailing comments). Nested history does not supply those fields; duplicate direct keys and unsupported forms are refused. This is a restricted package schema, not a general YAML parser. Catalog-free standalone and older packages keep their existing handling. Build and install also compare required runtime helper copies against the canonical tool; synchronize first if copies are stale.

The catalog validates owner/task metadata and exact directory coverage before installation; it is not an agent launcher. Source packages keep task-catalog.json as the authority and synchronize references/task-catalog.json for standalone use.

Read `references/runtime-evidence.md` only when execution, capture or freshness checking is needed. It uses Python standard-library modules and an explicitly selected project runner/Godot executable. Game evidence is written inside the game project, not this skill package. The helper's status cannot grant Gate approval or replace manual visual/player checks.

## Game project setup

For a new game, use installed `game-project-init`; for an existing game use `game-project-core`. Instantiate `templates/project-AGENTS.md` in the game root, merging existing instructions. Fill `<workflow-version>` from the installed skill's `references/workflow-manifest.yaml`; synchronization generates that copy from the package root manifest. Record owners, artifact identities and acceptance profile. Game outputs belong inside the game project.

For project-local installation, install to a dedicated directory using the same installer, then explicitly reference that installed path/version from the game's root AGENTS.md. Keeping the extracted compact ZIP beside the game does not connect the workflow or assemble resources.

Existing game records retain their history. Apply 0.1 to affected scope; do not reopen unrelated accepted work. Explicitly solo local-use projects can use `solo-local` with identified self-check and user acceptance; existing profiles remain until an authorized change. Missing required execution or player observation remains missing. Incomplete work may be handed over as `LIMITED` without declaring G6 PASS or complete game acceptance.
