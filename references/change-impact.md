# Change Impact Protocol v5.2

Start from the project's current artifact index. It locates version metadata in `outputs/workflow/artifacts/<id>/<version>.yaml` or an explicitly linked combined-record section. Both formats identify actual artifact versions and consumed fields/behavior. Skill routing is not a data edge.

## Diagnose before changing

Classify relevant scope as LOCK (already correct and outside repair), TARGET (demonstrated defect or requested change), or RETURN_UPSTREAM (repair changes an accepted decision beyond this task's authority). Reuse evidence, do not invent a weakness for every correct item. For each TARGET record: observed defect -> required function/invariant -> smallest change -> expected gain -> regression boundary. This can be a short section of the existing change or delivery record.

## Close the affected scope

1. Resolve the accepted requirement/artifact version and explicit user change; preserve the prior version and reason.
2. Locate actual consumers in indexed metadata, including combined records. An unspecified consumed-field set requires inspection of the whole dependency, not automatic rewriting of it.
3. Close the necessary producer/consumer and state boundaries: the event that triggers the behavior, its consequence/feedback, and applicable pause/resume, scene entry/exit, save/load, failure/retry or asset-import boundaries. Include a boundary only when the changed behavior uses it.
4. Mark affected artifacts STALE and record why. An unaffected consumer keeps its evidence with a no-impact rationale. Follow actual consumers transitively until the closure ends; freeze the repair boundary and keep the rest LOCK.
5. Route and repair only that closure. Prefer function-equivalent implementation choices; changes to player agency, success/failure, reward/cost, event order, protected content or approved readability require the relevant authority unless already authorized by the current request.
6. Recheck the triggering defect and useful KEEP cases, including relevant boundary transitions. A new causal dependency expands the closure explicitly; it does not authorize unrelated restyling or a whole-project rewrite.
7. Rebind accepted outputs to new source versions and fresh evidence; invalidate only affected Gate/QA conclusions. Never relabel evidence for old bytes as testing the new content.

Local code/runtime fixes update the source of that behavior and affected tests/delivery records; they do not require rewriting unchanged upstream design. An authorized downstream-only exception is recorded with its scope and authoritative source location so the next build cannot silently restore old behavior. Game packaging must remain reproducible from those declared inputs.

Artifact dependencies are acyclic by version. Iteration creates new versions: package-v1 -> qa-v1 -> repaired-package-v2 -> qa-v2. The report reviewing package-v1 is not a material input into that same package-v1. A Gate references both. Route loops can exist without a data cycle.

Classify the resulting impact as LOCAL, DIRECT, TRANSITIVE or GATE. `All Owners` is a routing convenience and does not expand a change closure.
