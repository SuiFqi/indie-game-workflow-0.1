# Scoped interaction and numeric checks

Read only for UI/input/accessibility or progression/economy behavior in the requested task. System design owns expected behavior, implementation owns technical choices, QA owns findings and evidence. Use existing requirement IDs and records; no new owner, mandatory screen document or fixed tester count.

## Interaction

Identify the player task, entry state, supported input/device, visible information, available action, next state and feedback. For each affected screen or HUD, choose relevant cases:
- Initial focus, navigation order, mouse/keyboard/gamepad switching only for promised inputs; focus returns to a usable target after a popup or pause.
- Confirm/cancel/back semantics, held/repeated input, disabled controls and interruption; no unintended double purchase/action.
- Pause/resume, scene reload and failure/retry preserve the intended state and return control.
- Text/content extremes, supported viewport/aspect, scaling and intended language; inspect actual clipping/overflow, not just resource existence.
- Remapping, non-color cues, readable text and motion/audio preferences when applicable to the intended users and scope. Do not invent a requirement to support every device or feature.
- Save/load/settings error and recovery paths only when that behavior exists.

A reference diagram or brief screen table can clarify a consequential flow; a small repair needs no new UX bible. Distinguish a render, an executed action/state transition, and what an observed player understood. Use runtime-evidence.md for optional captures; it does not automate input or establish usability. Main owners need only the relevant subset.

## Numeric rules and repeated play

For a numeric question record variables, units, update interval, legal ranges, source/sink or reward/cost, and an example transition. Use the game's intended timescale and authoritative tuning source. Select useful early/late/extreme states, dominant-strategy and exhaustion hypotheses, and a small reproducible simulation or calculation where that can disconfirm an assumption. Preserve inputs, outputs, seed when used, and the changed source version.

A wrong formula or violated invariant can be demonstrated computationally; difficulty, fairness and enjoyment remain experience hypotheses requiring appropriate observations under playtest-protocol.md. Do not add economy/progression, telemetry, a simulation framework or external tuning files to a game that does not need them. Inspector values or existing engine resources may be the smallest sufficient tuning source.

Useful source guidance, not universal mandates: Game Accessibility Guidelines and Godot UI navigation. Resolve project scope and actual engine version before implementation.

