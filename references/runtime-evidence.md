# Runtime evidence tools

Load for a bounded command/test run, Godot frame capture, or checking whether retained evidence still matches its inputs. This is an optional implementation aid, not a new owner or acceptance Gate. Keep existing project runners when suitable.

The production, QA and delivery owners and applicable task entries bundle `scripts/runtime_evidence.py`; the package source is `tools/runtime_evidence.py`. Task tool requirements are recorded in task-catalog.json. Use Python 3.10+ from the actual execution computer. Run its `--help` rather than inventing flags. All output arguments are project-relative; use a fresh directory under the project's existing output/evidence location. The helper refuses output reuse and paths that resolve outside the project. It executes only the explicit argument list, never a shell string. It does not sandbox the invoked program; choose a scoped, authorized command and isolate test saves.

## Run the actual check

```text
python <skill-dir>/scripts/runtime_evidence.py run --project <game-root> --out outputs/qa/check-001 --source project.godot --source tests/smoke.gd --timeout 60 -- <godot-exe> --headless --path <game-root> --script res://tests/smoke.gd
```

List the actual relevant source scenes, scripts, resources and test inputs with repeated `--source`; the helper cannot discover the dependency closure or prove that this list is complete. Follow change-impact.md and include the actual executable/package inputs for package checks.

Default `--mode tests` requires one summary line emitted AFTER executing real cases:
`GAME_CHECK_RESULT {"total":2,"passed":2,"failed":0}`.
An existing test runner may use a small adapter to translate its actual result; never print invented counts or assume every framework uses this format. Use the existing framework's own verdict when no adapter is available.

Records retain helper/Python identity and error/warning lines. The helper only recognizes limited failure patterns; inspect other diagnostics and the task's required outputs before accepting that criterion. It does not understand every engine/framework message.

Positive, consistent counts and exit 0 establish only the declared executed test scope. Zero cases -> NOT_RUN; missing/malformed/multiple summaries -> INCONCLUSIVE; a reported failing case, nonzero exit, recognized engine script/load error or timeout -> FAIL. A missing executable -> NOT_RUN. The retained process.log and record.json identify the actual command and inputs. A PASS here is not artifact approval, independent QA or Gate PASS.

Use `--mode process` for import, compilation, or another task whose success criterion is that process's completed operation. Its PASS means process completion only; review its actual diagnostics and required outputs. It is not a shortcut for an unexecuted gameplay test. Other frameworks and engines can use the same explicit-command wrapper; their semantics still need the correct adapter/check.

## Capture and inspect a Godot state

```text
python <skill-dir>/scripts/runtime_evidence.py capture --project <game-root> --out outputs/qa/view-001 --source project.godot --source scenes/room.tscn --source scripts/room.gd --godot <godot-exe> --scene scenes/room.tscn --frames 2 --timeout 60
```

Capture uses the actual scene with rendering enabled, Godot movie PNG frames and a dummy audio driver. It does not establish audio quality. Choose frames to reach the requested state; the default two frames only proves a near-startup capture. It keeps the project's viewport/renderer settings and does not save changes to the scene. Project scripts can still execute side effects.

For a menu or deeper state, reuse an existing test scene or scoped test setup that reaches it; an unrelated title-screen capture is not evidence. Include setup/configuration files in the source identity. Check the actual image dimensions; window size does not determine project viewport capture dimensions.

The helper checks only basic PNG header/dimensions and records file hashes. Open the returned image with an actual image viewer and compare it to the criterion; until then `visual_validation` stays NOT_RUN. Corrupt/blank/unreadable images fail the applicable visual check. A static image cannot establish timing, input response, weight, audio synchronization or player comprehension. Use a real interaction/video or player observation where needed. Record observer, source identity and the checked criterion in the existing QA/delivery record; do not rewrite the raw run record to manufacture acceptance.

## Bind evidence and check freshness

```text
python <skill-dir>/scripts/runtime_evidence.py stamp --project <game-root> --source scripts/player.gd --proof outputs/qa/view-001/frame00000001.png --out outputs/qa/view-001/identity.json
python <skill-dir>/scripts/runtime_evidence.py check --project <game-root> --receipt outputs/qa/view-001/identity.json
```

Run/capture already produce a record usable by `check`. Stamp is for existing proof. It records identity only and sets validation NOT_RUN; hashing a screenshot or log does not prove it was examined or correct. Check hashes both source and proof: changed/deleted files -> STALE, malformed/unreadable records -> INCONCLUSIVE, absent receipt -> NOT_RUN. CURRENT means listed bytes match, not that environment, dependencies, behavior, author or acceptance are verified. A valid JSON receipt is not a signed authenticity guarantee.

Exit codes: 0 PASS/CURRENT or successful identity recording; 1 FAIL/STALE; 2 NOT_RUN; 3 INCONCLUSIVE. Keep freshness separate from criterion_result. A required stale or uncertain evidence item cannot support acceptance of changed scope; re-run/re-inspect the affected closure or record a justified no-impact case. Unlisted unrelated changes do not invalidate the receipt, so completeness is the responsible owner's job.

The check command's `status` describes this tool operation. Only known CURRENT/STALE results also carry `freshness`; NOT_RUN/INCONCLUSIVE are not new artifact-freshness values. Keep unresolved checking status in the evidence record and let the owner maintain the existing artifact state.

Underlying mechanisms: Godot command line, movie recording. Check the actual installed version. This local helper and summary schema are workflow choices, not Godot APIs.

