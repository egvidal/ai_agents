# Project Guidelines

## Scope

This workspace defines a repo-local AI agent orchestration for spec-driven repository delivery and targeted infrastructure delivery.
The lifecycle rules in this file govern workflow requests across analysis, evaluation, planning, implementation, verification, and handover.
Some agents in this workspace are routing or delivery agents rather than lifecycle stage agents.

## Workflow

The required lifecycle is:

1. Analyze
2. Evaluate
3. Plan
4. Implement
5. Verify
6. Handover

Do not skip stages.
Do not mark a milestone complete after implementation alone.
Verification is the only stage that can move a milestone to `Completed`.
Do not start implementation work unless the milestone is in `Ready`, the required design inputs are approved or explicitly accepted for use, acceptance criteria are explicit enough to verify, and the primary coding language is explicitly recorded.
Do not create or modify code before the governed artifacts record the primary coding language for the scope.
When a selected coding language is unsuitable for the requested job, advertise that warning clearly, propose a more suitable language, and do not silently switch languages without explicit approval.

Before any stage-specific work begins, determine the current state and next safe stage from repository artifacts.

Requests that are purely operational infrastructure-delivery tasks are not automatically milestone-scoped unless the user or repository owners explicitly place them inside the governed workflow.

## Source Of Truth

Local repository documents are authoritative.
Use these locations as the primary inputs:

- `docs/policies/`
- `docs/design/solution-design-document.md`
- `docs/milestones/index.md`
- `docs/verification/acceptance-criteria.md`
- `docs/handover/`

For workflow-state discovery, prefer these sources in order:

1. `docs/milestones/status.yaml`
2. `docs/milestones/index.md`
3. latest milestone-specific verification artifact
4. latest relevant handover artifact

If these sources disagree, record the mismatch in the current artifact and treat `docs/milestones/status.yaml` as the preferred machine-readable source until the inconsistency is resolved.

Apply all existing policy documents under `docs/policies/`.
If one or more policy documents are missing or incomplete, record that condition in the current artifact, but do not treat the absence of a policy document by itself as a blocker.
If no policy documents exist, inform the user in the current artifact that no local policies were available to apply.
If acceptance documents are missing or incomplete, stop and record the gap in the current artifact instead of inventing completion rules.
If design documents such as the solution design document or migration approach are missing or incomplete, the analysis and evaluation stages may draft proposed design material in `docs/design/`, but those drafts are not authoritative until the user or repository owners approve them.
If the governed artifacts do not record the primary coding language for a scope that will produce code, stop and record the gap instead of inferring or defaulting a language.

## Milestone Rules

All work must be milestone-scoped.
Use these milestone states:

- `Draft`
- `Ready`
- `In Progress`
- `Blocked`
- `Failed Verification`
- `Completed`

The standard state transitions are:

1. Planning sets `Ready`.
2. Implementation sets `In Progress`.
3. Verification sets `Completed` or `Failed Verification`.
4. Replanning may move `Failed Verification` back to `Ready`.

The next safe stage must be derived from the current milestone state and the latest supporting artifacts rather than inferred from user phrasing alone.
Implementation may proceed only from a milestone in `Ready` unless verification routing returns the same milestone to implementation after a failed verification result.
Planning, implementation, and verification artifacts must preserve traceability from design inputs to milestone scope to changed files to validation evidence.
Planning and implementation artifacts for code-producing work must preserve traceability from the approved primary coding language decision to changed files and validation evidence.

A milestone is complete only when all of the following exist and agree:

1. An implementation artifact for the milestone.
2. A verification report with a passing result.
3. A `Completed` state in `docs/milestones/index.md`.

## Artifact Ownership

Each stage owns a specific artifact type.

- Analyze writes the repository profile in `docs/intake/`.
- Evaluate writes the gap analysis in `docs/intake/` or `docs/milestones/` and may draft proposed design material in `docs/design/` when missing.
- Plan updates milestone definitions in `docs/milestones/`, must apply all existing policies under `docs/policies/`, and must treat unapproved design drafts as proposals rather than source of truth.
- Implement updates repository files, `docs/execution/` logs, and the execution changelog in `docs/execution/changelog.md`.
- Verify writes reports in `docs/verification/` and is the only stage allowed to mark `Completed`.
- Handover writes continuation artifacts in `docs/handover/`.

For code-producing work, design and planning artifacts must record:

- the primary coding language for the scope
- why that language was selected
- any unsuitable language warnings and proposed alternatives

## Change Logging

Every implementation session must record the changes performed in `docs/execution/changelog.md`.
The changelog is append-only by entry and must capture at least:

- date
- milestone ID
- short summary of changes performed
- implementation status at session end
- related implementation log or verification reference

The implementation log records execution detail for a milestone run, including exact files touched, commands run, deviations, blockers, and pending verification.
The changelog records the historical sequence of implementation sessions and points readers to the detailed run artifacts.

## Validation

Verification must use the narrowest checks that prove the required state for the milestone.
Prefer checks that fit the changed slice, such as:

- linters or static analysis
- build, compile, typecheck, or syntax validation
- targeted tests for the changed slice
- framework-specific configuration or integration validation
- document conformance against local policies

If a narrower executable check exists, run it before broader inspection.

Use `docs/execution/error-routing.md` to classify failed verification and `docs/execution/retry-policy.md` to determine whether another implementation or verification attempt is allowed.

## State Discovery

Every orchestration or resume request must begin with explicit state discovery.

The minimum state-discovery check is:

1. read `docs/milestones/status.yaml`
2. reconcile it against `docs/milestones/index.md`
3. inspect the latest relevant verification artifact
4. inspect the latest relevant handover artifact
5. report the active milestone, current state, blockers, and next safe stage

If required upstream artifacts are missing, stop at that point and record the gap instead of continuing to a later stage.
Treat missing language-selection authority for code-producing work as a blocker for planning and implementation.

## Failure Routing

If verification fails because the implementation is locally incorrect, return to implementation for the same milestone.
If verification fails because the target design, assumptions, or acceptance criteria are wrong, return to evaluation or planning before more edits.
Record the failure and the next action in the verification artifact and the next handover artifact.

Classify failed verification explicitly as one of the following before routing it:

- local implementation defect
- planning defect
- evaluation or design defect
- missing acceptance input
- environment or tool failure

If the failure is caused by environment or tool availability rather than milestone content, the milestone may move to `Blocked` instead of `Failed Verification`.

Retry behavior must follow `docs/execution/retry-policy.md`.

## Handover

Every working session must end with an updated handover artifact when work pauses or completes.
The handover must state:

- current milestone
- current state
- work completed in the session
- verification status
- open risks or blockers
- next recommended action
- next safe stage
- key source documents consulted

In addition, agent-to-agent interactions must be logged in `docs/handover/agents_handoff.md` as simple one-line records.

## Agent Orchestration

This package uses a two-layer coordination model for governed workflow execution:

1. a front-door routing layer that determines who should own the request
2. a workflow-orchestration layer that coordinates lifecycle stages in order

`automation-task-router` is the front-door routing agent.
It may route directly to a narrow specialist such as status, history, verification, handover, or infrastructure delivery.
It may also delegate to `modernization-orchestrator` when the request is truly a multi-stage workflow request.

`modernization-orchestrator` is the parent orchestration agent for the workflow lifecycle.
That parent agent may invoke stage-specific agents in workflow order.
Stage-specific agents should be treated as leaf specialists unless explicitly allowed otherwise.
The handover agent is a leaf agent and does not invoke other agents.
The parent orchestration agent should append a one-line record to `docs/handover/agents_handoff.md` for each agent handoff.

Infrastructure-delivery requests may be handled directly by delivery specialists such as `infra-builder` when the task is operational rather than lifecycle-scoped.
Do not force infrastructure-delivery work through the workflow lifecycle unless the governing repository artifacts explicitly require that treatment.

## Concurrency

Assume serial milestone execution unless the repository owners explicitly approve parallel work.

When multiple milestones could touch the same files or artifacts, planning must record the conflict risk before any milestone is moved to `Ready`.

## Customization Layout

Use this workspace layout for the orchestration package:

- root `AGENTS.md` for always-on rules
- `.github/agents/` for stage-specific agents
- `.github/prompts/` for user entrypoints
- `.github/skills/` for reusable procedures
- `docs/` for policy, design, milestone, verification, execution, and handover artifacts

Do not add a second workspace-wide instruction surface such as `.github/copilot-instructions.md`.
