# QA Protocol v5.6

QA may inspect incomplete, stale or failed artifacts at any stage. It reports facts and routes repairs; it does not edit the reviewed product or substitute personal taste for approved choices.

## Review input and identity

Lock the target content identity, accepted requirement versions, relevant assets/state boundaries, acceptance contract/version and target environment. Check actual content and runnable form instead of assuming a filename proves its type. Missing companion inputs allow a limited review but prevent unsupported fidelity/coverage claims. Use the accepted revision, not a superseded brief, unless the explicit task is a historical-source audit.

Identify producer and reviewer (separate context/task or named human). A producer changing its role label is still doing a self-check. First independent review receives the smallest complete source/evidence bundle, without the producer's proposed verdict or expected findings. Follow-up review also receives the existing finding ledger and repair evidence to preserve issue continuity. If no independent reviewer is available, use the recorded profile from `gate-protocol.md`: independent-review remains pending; solo-local may use honestly labeled self-checks and user acceptance. In either case continue permitted preparation and report the evidence limits.

## Check in useful order

1. Confirm source authority, actual artifact type, identity, scope and applicable approval.
2. Check forward and reverse requirement coverage: every approved function has a carrier/check or approved disposition; every material new behavior has an authorized source. One requirement may use many implementation sites.
3. Check relevant causal/state boundaries and claimed runtime behavior, then player-visible feedback/readability, then applicable resource/platform constraints.
4. Classify observed facts versus uncertainty and route the smallest repair. Preserve already-correct choices.

Executable correctness, available feedback and player understanding are separate claims. A state change or log may prove logic; visual/audio inspection may prove a cue is present/readable under stated conditions; player observation is needed to claim players actually understood or enjoyed it. Missing evidence remains NOT_RUN/INCONCLUSIVE at that level. Do not turn every code fix into a player study.

## One continuing finding record

Maintain one logical ledger per milestone/repair scope, using the existing QA record and append-only version history or a resolvable repository revision. Carry stable finding IDs across repair, packaging and context changes; do not create a clean report that forgets previous open issues. Each finding names requirement/location, defect and observed evidence, owner, repair boundary, status and version-bound retest evidence.

OPEN remains OPEN when merely assigned, routed or reported fixed. CLOSED needs relevant retest evidence. A changed artifact/contract/environment invalidates affected closures; unaffected evidence may be retained with its exact scope and rationale. Each criterion records expected/observed results and PASS, FAIL, INCONCLUSIVE or NOT_RUN, including meaningful missing coverage.

Applicable checks include startup, input, core loop, completion/failure/retry, pause, save/load, transitions, feedback/accessibility, asset integration and measured performance. Budgets and blocker severity come from the project, not universal quotas.

For player-facing acceptance, inspect the actual agreed run configuration/delivered form for unintended development overlays, paths/collision drawings, node labels or debug controls in relevant startup/play/pause/retry states. Verify normal feedback remains readable and development controls cannot be triggered accidentally. Approved gameplay grids/routes remain valid design. Source searches or headless checks alone cannot pass this visual criterion; unavailable inspection stays NOT_RUN. Reuse the exact-package checks below when export is in scope.

## Acceptance and final packaging

Review only the changed closure plus necessary KEEP/boundary checks after a local fix. Formal milestone evidence can reuse current verified coverage; reviewing the same unchanged behavior at each Gate need not launch another full audit or another agent.

Final packaging can alter actual executable/asset behavior. Bind target/representative-environment launch and scoped runtime smoke checks to the final package bytes; retain unaffected gameplay evidence, but editor/earlier-build checks alone do not prove the package works. A content change invalidates affected package evidence. Equivalent read-only inventory or documentation work does not automatically reopen gameplay review.

Use `templates/qa-record.md`. Gate PASS requires current required evidence, review under the recorded acceptance profile and closed blocking findings. Keep ordinary repair details in the ledger; surface concise findings when requested or when user action is needed. Scope, creative trade-offs or missing access that only the user can resolve should be concrete, not a request to reapprove routine repairs.

## Complete-game and delivery coverage

Use `playtest-protocol.md` when acceptance depends on observed player understanding or experience across runs/stages. State the promised device/OS/input scope and why chosen representative environments cover its relevant risks; report untested differences without implying universal compatibility. A single-device prototype needs no broad compatibility matrix.

For a long-lived project, cross-machine handoff or a formal local build with a material reproducibility risk, implementation/build delivery demonstrates restoration from the declared source and tool/dependency versions in a fresh location without relying on undeclared files or old caches. QA inspects the result; distinguish reproducible functionality from byte-identical builds. Do not mandate CI, downloading a new toolchain or repeating restoration for every local edit. If access prevents execution, record the precise limit and narrow the acceptance claim.

For solo-local, the same producer may execute checks, but the QA record must label that identity and `producer-self-check`; switching to this skill does not create independence. Apply the result definitions in `evidence-protocol.md` and the missing-evidence/limited-handoff path in `gate-protocol.md`. QA still routes repairs rather than editing during the review pass.
