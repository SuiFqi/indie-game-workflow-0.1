# Gate Protocol v5.6

Gates are acceptance milestones. A record is PASS, HOLD or RETURN and names the scope, approved artifacts/versions, evidence, open risks and permitted next work. Only `game-project-core` records a Gate decision from the user's/project authority and required review evidence. Other owners submit artifacts and recommendations.

## Decision namespace and precedence

`gate_decision` is separate from `criterion_result`/artifact `validation`. It is one of:
- PASS: all applicable required criteria for the declared profile and exact scope have current supporting evidence, necessary authority acceptance is recorded, and no required blocker remains.
- HOLD: acceptance is not established because required work, evidence, access or a decision is still missing/inconclusive, or a defect can be repaired within accepted intent. Name the gap, owner, next action and permitted work.
- RETURN: completing the scope requires a change or resolution of accepted upstream intent outside the current owner's authority (for example contradictory requirements or an unaffordable protected scope). Name the decision owner and the bounded choice needed. It is not a synonym for any failed test.

Decide RETURN first when an unresolved authority/intent conflict exists; otherwise HOLD for unmet requirements; otherwise PASS. A known failed test normally means HOLD and local repair, not automatic RETURN. A NOT_RUN criterion means HOLD only if required for that scope; document genuine N/A separately from a test result. User preference acceptance cannot convert an unexecuted runtime check to PASS. A changed candidate invalidates affected acceptance and is reevaluated from current evidence; preserve the old decision as history.

## Acceptance profiles

Record the applicable profile at project setup or the current bounded task. An explicitly solo, local-use project uses `solo-local`; otherwise retain the project's existing profile or use `independent-review`. A later profile change must be an explicit project/user decision, not a way to hide a failed test.

- `independent-review`: G3-G6 require a reviewer distinct from the producer, which can be another agent context or a named human. One independent scope review may support multiple Gates while its evidence stays current.
- `solo-local`: the developer's identified self-check plus the user's acceptance can satisfy local milestone review. Record reviewer identity and origin as `producer-self-check`; never call it independent QA. Use an independent reviewer when available and relevant, but its absence alone does not block this profile.

Both profiles require actual execution for claimed runnable behavior and actual player observation for required claims about player understanding/experience. The user may be the sole observed player for a personal-use game; record prior familiarity, assistance and scope limits. No fixed tester count is imposed, and AI predictions are never player observations. Criteria not needed for the approved personal-use scope may be explicitly N/A with a reason; already-required criteria can only be removed through an authorized scope change, with the prior evidence preserved.

## Work before milestones

Exploration and read-only QA need no prior Gate. An authorized bounded prototype needs only enough constraints to run its declared experiment; provisional platform/style choices stay explicit. A prototype can inform G1. A slice can be implemented and tested after the relevant G2 specifications are ready and BEFORE G3 passes. Asset production may create the authorized prototype/slice assets at that point. Full content expansion follows G3.

## Acceptance registry

| Milestone | Evidence needed to PASS | Permitted next work |
| --- | --- | --- |
| G0 Project Definition | Confirmed scope/non-goals and complete-game criteria, audience/platform, engine choice or explicit feasibility experiment, resources and applicable capability owners; project index and acceptance profile recorded | Core design and bounded feasibility work |
| G1 Core Experience | Approved core-loop hypothesis; bounded playable/prototype observation against stated success criteria, with limitations and revision decision | Relevant systems and direction definition |
| G2 Direction | Confirmed applicable gameplay/system and visual specifications; scoped slice acceptance criteria | Produce, integrate and test the slice |
| G3 Vertical Slice | Actual end-to-end slice; startup, core action, feedback and applicable completion/failure/retry paths; review under the selected acceptance profile and actual player observation for applicable scoped experience criteria; when expanding repeated content, representative production-cost evidence and a feasible remaining plan under production-planning.md; unresolved risks explicit | Content expansion inside the validated experience and demonstrated production scope |
| G4 Content Production | Intended content inventory integrated; scope coverage, asset import and applicable budget evidence | Complete-build testing and fixes |
| G5 Playable Alpha | Complete intended playable scope; QA coverage and reproducible findings against exact build; applicable full-run or cross-stage experience evidence under playtest-protocol.md; blocking defects closed or scope explicitly revised upstream | Prepare local delivery candidate |
| G6 Local Delivery | Exact local playable delivery from accepted inputs, with editable source; actual launch/runtime evidence and review under the selected profile for the promised device/input scope, covering the actual packaged bytes when a package is requested; required blockers closed; opening/playing instructions | Deliver the scoped game locally |

A Gate can accept only evidence that is current for its scope. Missing execution evidence yields HOLD, not a text-only PASS. For G3-G6 apply the recorded acceptance profile; the producer can never be labeled an independent acceptor. Early decision milestones can use recorded user/project acceptance and concrete experiment observations without introducing another mandatory agent.

## Owner contributions

- Init -> G0; core design + prototype implementation/observations -> G1.
- System design + applicable visual direction -> G2.
- Applicable world, level, character and environment specs support G2/G3; N/A items require a short project reason, not fabricated documents.
- Asset production + implementation + QA -> G3/G4; QA also contributes at any earlier stage and to G5/G6.
- Build delivery + QA of the agreed delivered form -> G6. QA does not depend on G6 being passed.
- Feedback and governance work across milestones. No validated artifact is required merely to analyze a reproducible failure.

Project exceptions may adapt scope and nonessential criteria through explicit project authority, recording reason and limits; they cannot silently waive required evidence or falsify reviewer independence. A renamed phase cannot turn unexecuted tests into execution evidence. Changes invalidate only the affected scope and Gate evidence, following `change-impact.md`.

Local delivery follows the agreed form: a runnable editable project need not produce an unnecessary installer or executable. Technical acceptance and applicable player-observation criteria remain distinct. No store, marketing or public-launch work is required to finish this workflow.

## Missing evidence and limited handoff

HOLD or RETURN does not forbid delivering existing authorized files. Keep `handoff_status` separate: `ACCEPTED` means the agreed completion scope passed; `LIMITED` means actual files are delivered with outstanding acceptance items; `PENDING` means the requested files are not yet delivered. A limited handoff does not pass G6 or claim the full goal is complete.

| Missing item | Next responsible action | Work that may continue |
| --- | --- | --- |
| Engine/device execution | Implementation or a named executor runs the supplied source with reproducible steps; return logs and observations | Authorized source work, static checks and LIMITED source handoff |
| Reviewer for independent-review | Governance arranges another review context/human or asks for an explicit profile change if appropriate | Repairs, evidence preparation and LIMITED handoff |
| Required player observation | Core design supplies a bounded task; user/tester returns actual actions and assistance conditions | Technical validation and LIMITED playable handoff when runtime is verified |
| Upstream scope contradiction | Governance obtains the bounded decision from its owner | Unaffected approved work and clearly provisional handoff |

Use the base handoff in `skill-contract.md` with the applicable Gate/profile, completed checks, missing criteria, evidence owner and exact next action. Resume from that record; do not repeat passed unaffected work or create another approval just for the handoff.
