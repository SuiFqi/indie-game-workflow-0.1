# Capability Experiment Protocol v5

Use this when the user asks whether a Skill, workflow, or rule change genuinely improves capability.

## Freeze before run

Record: goal, non-goals, objective hard errors, soft-quality stop line, read/write whitelist, user confirmation gate, baseline version, candidate version, sample list, source fingerprint, and rollback parent.

## Four layers

1. **Known calibration** — verify fidelity and task interpretation. Do not count answer imitation as independent capability.
2. **Unknown forward** — agent sees clean source and current rules, not old answers or expected fixes. This is the main capability evidence.
3. **Reverse KEEP** — feed already-correct work and verify the agent does not force unnecessary changes.
4. **Full-load stress** — run realistic length/complexity after bounded samples pass.

## Promotion

Promote only when objective blockers are resolved, no meaningful negative regression is observed, realistic load remains usable, and the user confirms the actual output where required. Keep failed candidates and evidence.

## Stop condition

Do not chase theoretical 100%. Once hard blockers are zero and the remaining differences are unproven aesthetic preference or low-impact variance, record them as observation items rather than adding more rules.
