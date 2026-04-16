# Project Guidelines

## Scope

This workspace defines a repo-local AI agent orchestration for Ansible repository modernization.
All workflow rules in this file apply to every stage: analysis, evaluation, planning, implementation, verification, and handover.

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

## Source Of Truth

Local repository documents are authoritative.
Use these locations as the primary inputs:

- `docs/policies/ansible-best-practices.md`
- `docs/policies/naming-conventions.md`
- `docs/design/solution-design-document.md`
- `docs/milestones/index.md`
- `docs/verification/acceptance-criteria.md`
- `docs/handover/`

Apply all existing policy documents under `docs/policies/`.
If one or more policy documents are missing or incomplete, record that condition in the current artifact, but do not treat the absence of a policy document by itself as a blocker.
If no policy documents exist, inform the user in the current artifact that no local policies were available to apply.
If acceptance documents are missing or incomplete, stop and record the gap in the current artifact instead of inventing completion rules.
If design documents such as the solution design document or migration approach are missing or incomplete, the analysis and evaluation stages may draft proposed design material in `docs/design/`, but those drafts are not authoritative until the user or repository owners approve them.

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

A milestone is complete only when all of the following exist and agree:

1. An implementation artifact for the milestone.
2. A verification report with a passing result.
3. A `Completed` state in `docs/milestones/index.md`.

## Artifact Ownership

Each stage owns a specific artifact type.

- Analyze writes the repository profile in `docs/intake/`.
- Evaluate writes the modernization gap analysis in `docs/intake/` or `docs/milestones/` and may draft proposed design material in `docs/design/` when missing.
- Plan updates milestone definitions in `docs/milestones/`, must apply all existing policies under `docs/policies/`, and must treat unapproved design drafts as proposals rather than source of truth.
- Implement updates repository files, `docs/execution/` logs, and the execution changelog in `docs/execution/changelog.md`.
- Verify writes reports in `docs/verification/` and is the only stage allowed to mark `Completed`.
- Handover writes continuation artifacts in `docs/handover/`.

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
For Ansible repositories, prefer relevant checks such as:

- `ansible-lint`
- playbook or role syntax validation
- targeted tests for the changed slice
- inventory validation
- document conformance against local policies

If a narrower executable check exists, run it before broader inspection.

## Failure Routing

If verification fails because the implementation is locally incorrect, return to implementation for the same milestone.
If verification fails because the target design, assumptions, or acceptance criteria are wrong, return to evaluation or planning before more edits.
Record the failure and the next action in the verification artifact and the next handover artifact.

## Handover

Every working session must end with an updated handover artifact when work pauses or completes.
The handover must state:

- current milestone
- current state
- work completed in the session
- verification status
- open risks or blockers
- next recommended action
- key source documents consulted

In addition, agent-to-agent interactions must be logged in `docs/handover/agents_handoff.md` as simple one-line records.

## Agent Orchestration

The workflow may be coordinated by a dedicated parent orchestration agent.
That parent agent may invoke stage-specific agents in workflow order.
Stage-specific agents should be treated as leaf specialists unless explicitly allowed otherwise.
The handover agent is a leaf agent and does not invoke other agents.
The parent orchestration agent should append a one-line record to `docs/handover/agents_handoff.md` for each agent handoff.

## Customization Layout

Use this workspace layout for the orchestration package:

- root `AGENTS.md` for always-on rules
- `.github/agents/` for stage-specific agents
- `.github/prompts/` for user entrypoints
- `.github/skills/` for reusable procedures
- `docs/` for policy, design, milestone, verification, execution, and handover artifacts

Do not add a second workspace-wide instruction surface such as `.github/copilot-instructions.md`.
