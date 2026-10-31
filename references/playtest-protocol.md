# Gameplay Observation v5.5

Use when a decision depends on what players understand, choose or experience. `game-core-design` owns the question and design interpretation; relevant system/level owners supply criteria, implementation supplies the versioned playable task, and `game-qa` checks the evidence and its limits. A real player or executor supplies observations. An agent's predicted response or static reasoning is not a human playtest.

## A small usable observation record

Use a section in the existing core/QA record or `templates/playtest-record.md`. Record the question, exact build, relevant target-player background, task, starting state, device and assistance conditions. Avoid unnecessary participant identifying data. Separate unassisted play from prompted or tutorial-assisted play; log assistance rather than counting it as spontaneous understanding. The assistance condition should match the question, not a universal ban on tutorials or explanations.

Record actions, choices, stalls, retries and relevant timing, then the player's reported interpretation or preference separately. Link observations to the tested question and distinguish observed facts, interpretation and unknowns. Compare revisions under sufficiently comparable task/participant/assistance conditions and state confounds. Small qualitative tests can guide a local decision; they do not establish a population-wide enjoyment or retention claim. Choose the sample and observation length for the risk and question, without a mandatory participant count or KPI.

The record ends in keep, revise or a bounded next test, with the supported scope and remaining uncertainty. Existing user acceptance still governs creative preference. If no player observation is available, continue authorized implementation and technical checks while leaving player-understanding criteria NOT_RUN; do not manufacture observations to pass G1/G3.

## Experience across time

For games whose promise depends on progression, an economy, a sequence of levels or repeated runs, system design defines the relevant time scale, resource sources/sinks, reward/cost, unlock relationships and dominant-strategy or exhaustion hypotheses. Level/core design owns the intended teaching, challenge and variety over that span. Use applicable full-run or cross-stage observations and bounded models to test those hypotheses, including meaningful early/late or extreme states.

A model tests its stated assumptions; it is not evidence that players enjoyed the result. A short slice need not prove the whole game, but untested long-span claims remain explicit and are checked before accepting the corresponding complete-game scope. Abstract or very short games may mark these checks N/A. Do not add an economy, progression system or telemetry just to satisfy the workflow.
