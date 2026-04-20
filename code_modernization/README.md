# Ansible Modernization Agent Orchestration

This repository provides a repo-local AI agent orchestration for modernizing Ansible repositories in a controlled, milestone-based workflow.

It is designed for teams that want AI assistance without losing process discipline. The orchestration separates analysis, evaluation, planning, implementation, verification, and handover into explicit stages, each with defined artifacts and ownership.

## What This Is

This workspace is not an Ansible project by itself.

It is a reusable orchestration package that can be placed in, or adapted for, an Ansible repository so an AI-enabled workflow can:

- analyze the repository structure, purpose, and functionality
- evaluate modernization needs against local Ansible policies
- plan implementation as bounded milestones
- implement one milestone at a time
- verify required state before marking work complete
- create handover documentation so another developer or agent can continue

## Scope

The scope is intentionally narrow:

- target domain: Ansible repository modernization
- control model: milestone-based workflow
- completion rule: implementation is not complete until verification passes
- source of truth: local repository documents inside `docs/`

This orchestration is meant for repository-local use. It assumes the standards, design, milestone definitions, and verification rules are versioned with the work.

## Core Principle

The most important rule in this repository is simple:

> A milestone is complete only when the required state is verified.

That means code changes alone are not enough. A milestone reaches `Completed` only when all of the following exist and agree:

1. an implementation artifact
2. a passing verification artifact
3. a `Completed` state in `docs/milestones/index.md`

## Workflow

The required workflow is:

1. Analyze
2. Evaluate
3. Plan
4. Implement
5. Verify
6. Handover

These stages are defined in [AGENTS.md](./AGENTS.md). They should not be skipped or collapsed into a single undifferentiated AI task.

## Repository Layout

### Always-On Rules

- `AGENTS.md`

This is the single workspace-wide instruction surface for the orchestration. It defines the lifecycle, milestone rules, artifact ownership, verification policy, and handover expectations.

### Custom Agents

- `.github/agents/modernization-orchestrator.agent.md`
- `.github/agents/repository-analysis.agent.md`
- `.github/agents/modernization-evaluator.agent.md`
- `.github/agents/milestone-planner.agent.md`
- `.github/agents/milestone-implementer.agent.md`
- `.github/agents/milestone-verifier.agent.md`
- `.github/agents/session-handover.agent.md`

The parent orchestrator coordinates the workflow. The stage-specific agents remain narrow leaf specialists so the workflow remains explicit and auditable.

### Prompts

- `.github/prompts/orchestrate-modernization.prompt.md`
- `.github/prompts/analyze-repository.prompt.md`
- `.github/prompts/evaluate-modernization.prompt.md`
- `.github/prompts/plan-milestones.prompt.md`
- `.github/prompts/implement-milestone.prompt.md`
- `.github/prompts/verify-milestone.prompt.md`
- `.github/prompts/create-handover.prompt.md`

These are the primary user entrypoints for running the workflow in chat. The orchestrator prompt is the preferred entrypoint when you want the workflow to coordinate stage transitions automatically.

### Skills

- `.github/skills/ansible-repository-analysis/`
- `.github/skills/ansible-modernization-evaluation/`
- `.github/skills/milestone-planning/`
- `.github/skills/milestone-implementation/`
- `.github/skills/implementation-debugging/`
- `.github/skills/milestone-review/`
- `.github/skills/policy-conformance-check/`
- `.github/skills/milestone-verification/`
- `.github/skills/verification-failure-triage/`
- `.github/skills/session-handover/`

These contain reusable procedures for the most repeatable parts of the workflow, including analysis, evaluation, planning, implementation, debugging, review, policy application, verification, failure routing, and handover.

### Source-Of-Truth Documents

- `docs/intake/`
- `docs/policies/`
- `docs/design/`
- `docs/milestones/`
- `docs/execution/`
- `docs/verification/`
- `docs/handover/`

These documents are the operating memory of the workflow. The agents are expected to read and update them rather than rely on chat context alone.

Agent-to-agent interactions are also logged as one-line records in `docs/handover/agents_handoff.md`.

The implementation stage also maintains a historical changelog in `docs/execution/changelog.md`.
That changelog is a lightweight index of implementation sessions, not the full execution record.
The changelog entry format is kept separately in `docs/execution/changelog-entry-template.md`.
While this repository is only modeling the workflow, keep `docs/execution/changelog.md` and `docs/handover/` free of dated runtime entries.
Create concrete changelog, implementation-log, and session-handover artifacts only when the agents are actually used for real work.

## The Documents That Matter Most

Before running the workflow on a real repository, populate these files with real content:

- `docs/policies/ansible-best-practices.md`
- `docs/policies/naming-conventions.md`
- `docs/design/solution-design-document.md`
- `docs/verification/acceptance-criteria.md`
- `docs/milestones/index.md`
- `docs/execution/changelog.md`
- `docs/execution/changelog-entry-template.md`

All existing policy files under `docs/policies/` are applied.
If one or more policy files are missing or incomplete, the workflow should record that condition, but missing policy files do not block planning or implementation by themselves.
If no policy files exist, the workflow should explicitly report that no local policies were available to apply.
If acceptance files are missing, incomplete, or still placeholder-only, the workflow should stop and record the gap instead of inventing completion rules.
If design files are missing or incomplete, analysis and evaluation may draft proposed design material in `docs/design/`, but those drafts should be treated as proposals until the user or repository owners approve them.

## Who This Is For

This repository is useful for:

- developers modernizing legacy Ansible repositories
- teams that want AI assistance with explicit governance
- engineers who need milestone-scoped execution and verification evidence
- multi-session or multi-developer work that requires reliable handover

This repository is less suitable if the goal is a one-shot bulk refactor with no documented standards, milestones, or verification gates.

## How To Use This On A Real Repository

There are two practical ways to use this package.

### Option 1: Use It Inside The Target Repository

This is the recommended model.

1. Place this orchestration structure in the root of the Ansible repository you want to modernize.
2. Replace the placeholder policy and design documents with the real standards and SDD for that repository.
3. Define or refine the milestone index and milestone documents.
4. Use the prompts or agents to execute the workflow stage by stage.

This keeps the source code, the policy documents, the milestone state, and the verification evidence in one versioned location.

### Option 2: Use It As A Template Repository

You can also keep this repository as a template and copy its structure into each target Ansible repository before starting modernization work.

This is useful when you want a shared operating model across many repositories but still want each target repo to own its local policy, design, and milestone state.

## Recommended Operating Sequence

For a new repository, use this sequence.

### 1. Prepare The Inputs

Fill in the policy and design documents:

- best practices
- naming conventions
- solution design document
- shared acceptance criteria

Then ensure `docs/milestones/index.md` exists so the planning stage can generate or refine the milestone list.

If the design documents do not exist yet, analysis and evaluation may draft proposed design material to accelerate setup, but planning should treat those drafts as proposals until they are approved.
If policy files do not exist yet, the workflow may continue, but it should clearly report that no local policies were available to apply.

### 2. Analyze The Repository

Run the analysis entrypoint to build or update the repository profile.

Expected output:

- purpose
- structure
- functional areas
- risks
- open questions

### 3. Evaluate Modernization Needs

Run the evaluation entrypoint against the local policy documents.

Expected output:

- a gap analysis
- severity-based findings
- modernization recommendations
- deferred items

### 4. Plan Milestones

Use the SDD and evaluation artifacts to create bounded milestones.

Each milestone should contain:

- clear goal
- scope
- target files
- dependencies
- acceptance criteria
- verification plan

### 5. Implement One Milestone

Run implementation for one milestone only.

The implementation stage may edit code and documentation, update execution logs, and append the execution changelog, but it must not declare the milestone complete.

The expected split is:

- implementation log: detailed per-run execution record used by the verifier
- changelog: short historical ledger with links to the detailed artifacts

### 6. Verify The Milestone

Run verification using the milestone definition and acceptance criteria.

Verification should use the narrowest checks that prove the required state, such as:

- `ansible-lint`
- syntax validation
- targeted tests
- inventory validation
- document conformance review

The verifier is the only stage allowed to move a milestone to `Completed`.

### 7. Create A Handover

At the end of the session, generate a handover artifact that records:

- current milestone
- current state
- work completed
- verification status
- open risks or blockers
- next action
- key references

The session should also preserve the agent interaction trail in `docs/handover/agents_handoff.md`.

## How A New User Should Interact With It

In practice, a new user should not start by asking the AI to "modernize the repo" in one step.

Instead, either start with the orchestration entrypoint or use the stage prompts directly.

Preferred entrypoint:

1. orchestrate modernization

Stage-by-stage entrypoints:

1. analyze repository
2. evaluate modernization
3. plan milestones
4. implement milestone `<ID>`
5. verify milestone `<ID>`
6. create handover

This preserves traceability and keeps milestone state aligned with evidence.

## What Each Stage Writes

- Analyze writes intake artifacts in `docs/intake/`
- Evaluate writes gap analysis artifacts in `docs/intake/` or `docs/milestones/`
- Plan updates milestone files in `docs/milestones/`
- Implement updates repository files, logs, and the historical changelog in `docs/execution/`
- Verify writes reports in `docs/verification/`
- Handover writes continuation artifacts in `docs/handover/`

The parent orchestration agent appends one-line handoff records to `docs/handover/agents_handoff.md`.

This separation matters because it makes downstream review and resumption practical.

## Changelog Requirement

Every implementation session must append an entry to `docs/execution/changelog.md`.

Use the changelog for the historical record of what changed over time.
Use the implementation log for run-specific operational detail.

Each changelog entry should include at least:

- date
- milestone ID
- short change summary
- session end status
- related artifact references

Each implementation log should include the detailed execution context, including the exact files touched, commands run, decisions, deviations, blockers, and pending verification items.

For cleanliness, keep the live changelog as history only and keep the changelog entry template in `docs/execution/changelog-entry-template.md`.

## Status Model

Use these milestone states:

- `Draft`
- `Ready`
- `In Progress`
- `Blocked`
- `Failed Verification`
- `Completed`

Expected transitions:

1. Planning sets `Ready`
2. Implementation sets `In Progress`
3. Verification sets `Completed` or `Failed Verification`
4. Replanning may move `Failed Verification` back to `Ready`

## Failure Handling

If verification fails because the implementation is wrong, return to implementation for the same milestone.

If verification fails because the target state, assumptions, or acceptance criteria are wrong, return to evaluation or planning before more edits.

Do not force a milestone to `Completed` just because implementation work is expensive or mostly done.

## Why This Structure Exists

This structure exists to solve a common failure mode in AI-assisted repository work: the AI makes changes quickly, but the team loses control over what was decided, what standard was applied, what is actually complete, and what the next engineer should do.

This repository addresses that by making:

- standards explicit
- design explicit
- milestones explicit
- verification explicit
- handover explicit

## Current State Of This Repository

At the moment, this repository contains the orchestration scaffold and placeholder templates.

Before using it on a real Ansible codebase, replace placeholders with real repository-specific content.

## Next Step For A New User

If you are starting from scratch, the best first move is:

1. copy or place this structure into the target Ansible repository
2. fill in the policy and design documents
3. define the first milestone
4. run repository analysis

Once those are in place, the rest of the workflow becomes operational.
