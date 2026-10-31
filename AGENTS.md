# Indie Game Workflow Core 0.1

This package coordinates independent game development. Domain skills own decisions and production; project files own project-specific choices. Use only the work needed for the user's request.

## Start and route

1. Read the game's project AGENTS.md, current artifact index, and the requested owner or optional task entry.
2. Classify the request as exploration, definition, implementation/production, validation, feedback, or governance using `references/routing-matrix.md`.
3. Read `references/core-workflow.md`; load gate, change, or QA protocols only when that operation is needed.
4. Continue authorized work across owners without asking the user to repeat permission. Ask only for missing decisions that materially affect scope or for an action outside the existing authorization.

This revision has 15 responsibility owners and 11 optional task entries (26 discoverable skills). Task routing lives in references/task-routing.md and task-catalog.json. Select only the needed method; tiny work can stay directly with its owner. A direct task entry executes in the current context with its bundled references, without a parent invocation or mandatory agent. Keep one integrator and one evidence/finding ledger.

A recommendation request produces options. A design request produces a specification. An explicit request to build or generate authorizes the bounded production task, including routine reversible implementation choices. Public release, purchases, and account changes need their own applicable authorization. A project or package setup request does not imply publishing.

## Engine profile

Choose the engine and version from the project's requirements and available toolchain. Preserve an existing project's explicit engine choice. For Godot setup, implementation, asset import, QA or export, load `references/godot-4.md`; record the actual execution computer and verified engine/toolchain in the existing game project entry, not in package references. Engine availability is evidence, not assumed from the selected version.

Godot scene/project production is owned by the independently callable `godot-game-production`; `game-implementation` routes Godot tasks there and handles other engines. Design, asset creation, QA under the selected profile, feedback and final build delivery keep their existing owners.

## Production and experimentation

A small authorized prototype may precede G1/G2/G3. Record its hypothesis, scope, temporary choices, observation plan and output; use placeholders where authorized. Experimental results are evidence, not automatically approved final design. The completed vertical slice is evidence FOR G3, never a prerequisite for starting the slice.

For production scope, consume confirmed relevant specifications; preserve locked design intent and return material contradictions to their owner. Technical implementation details within that intent belong to implementation. Only relevant prerequisites apply: an abstract puzzle need not invent a character or world bible.

## Ownership and records

- `game-project-core` resolves routing, project records and Gate decisions; it does not replace domain skills.
- Each material task has one primary owner and a versioned, addressable deliverable. Use the indexed accepted source and scoped requirement coverage; core experience, one-writer integration and evidence rules live in `references/core-workflow.md`.
- Shared templates are read-only. Skill-local `templates/` works after standalone installation. Instantiate records inside the game project's `outputs/workflow/`, following `references/skill-contract.md`.
- Game source and engine assets live in normal project directories; records link to them. A build brief is not a playable build.
- Change propagation uses actual versioned artifact dependencies, not the skill routing graph. Follow `references/change-impact.md`.
- Preserve frozen versions and their evidence. Diagnose LOCK / TARGET / RETURN_UPSTREAM and close the relevant behavior/state dependencies before repair; details live in `references/change-impact.md`.

## Gates and validation

Use G0 Project Definition, G1 Core Experience, G2 Direction, G3 Vertical Slice, G4 Content Production, G5 Playable Alpha, G6 Local Delivery as acceptance milestones. Their admission evidence and permitted work are defined in `references/gate-protocol.md`; the words open/closed do not add an alternate state machine.

QA can inspect any stage, including incomplete or stale work. It identifies defects without rewriting the reviewed artifact. Producer self-checks remain self-checks. Record the independent reviewer/context or human tester; if none is available, apply the recorded acceptance profile and continue permitted preparation. Passing a milestone requires the evidence and review profile specified in `references/gate-protocol.md`; explicitly solo local-use projects can use honestly labeled self-checks plus user acceptance. LIMITED handoff is allowed while formal acceptance remains pending.

## Resume and handoff

At an actual task/context handoff or a substantial phase transition, let game-project-core update the existing project index with the compact resume block specified in `references/skill-contract.md`. Resume from accepted artifacts and outstanding work; a context change does not create another approval gate.

## Feedback and maintenance

Fix a demonstrated local defect locally. Change reusable rules only for demonstrated reusable contract defects or evidence-backed recurring mechanisms, with user authorization for the named maintenance scope and regression/KEEP evidence. Read `references/feedback-protocol.md` and, for capability claims, `references/experiment-protocol.md`. A validation role does not gain write access to external skills or projects.

Maintain root `references/` and `templates/` as this package's source; follow the maintenance/release sequence in INSTALL.md to synchronize, test, rebuild and verify a new compact ZIP. An expanded working tree is not the original published package, and its old package-manifest is not a current working-tree inventory. Installed project copies are not silently updated. This package does not install, alter, or invoke another personal or production workflow.

The root `workflow-manifest.yaml` is the package-version authority. Synchronization generates its skill-local `references/workflow-manifest.yaml` copy for independent installation. Fill the project template's workflow-version placeholder from that installed copy; document revision headings are separate.

## Complete-game delivery

The intended result is the complete scoped game, editable project and requested local playable output. Public launch, stores and marketing are outside completion criteria. For sustained work or content expansion, governance uses `references/production-planning.md`. For gameplay observations and applicable long-span experience checks, use `references/playtest-protocol.md`. Keep one existing project plan and evidence ledger; these protocols add no owner or Gate.
