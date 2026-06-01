# Spec-Driven Agent Orchestration Template

This repository is a repo-local VS Code agent package for structured spec-driven project delivery and targeted infrastructure delivery. It gives you a controlled workflow, specialized agents, reusable skills, and prompt entrypoints so you can use AI assistance without losing process discipline.

It is not an application by itself. It is the orchestration layer you place into, or adapt for, a target repository.

## What You Have Here

The package is built around six workflow stages:

1. Analyze
2. Evaluate
3. Plan
4. Implement
5. Verify
6. Handover

Those rules are defined in [AGENTS.md](/AGENTS.md). The repository also includes:

- custom agents under `.github/agents/`
- user entrypoint prompts under `.github/prompts/`
- reusable procedural skills under `.github/skills/`
- source-of-truth workflow documents under `docs/`

## Core Operating Model

This package assumes that governed workflow execution is controlled by repository-local documents, not by chat memory.

The important operating rules are:

- milestone work is staged and evidence-based
- verification is the only stage allowed to mark a milestone complete
- the current workflow state must be discovered from repository artifacts before work resumes
- design inputs can be proposed, conditionally approved, or approved
- a primary coding language must be explicitly decided before any code is created or modified
- agents may create new code only in the recorded primary coding language for the active scope
- if a chosen language is unsuitable, the workflow must warn, recommend a better-fit language, and stop for approval rather than silently switch
- implementation is allowed only from implementation-eligible milestones with authoritative design inputs and explicit acceptance criteria
- failure routing and retry behavior must be explicit

The default place to record the primary coding language is the solution design document plus any milestone-specific refinement. Policy documents under `docs/policies/` may further narrow or constrain that choice.

If you want the detailed rule set, read [AGENTS.md](/AGENTS.md) first.

## Available Agents

These agents are available in the workspace now.

### Control And Routing Agents

- `automation-task-router`: Use this as the generic front door when you are not sure which prompt or specialist should own the request. It routes common intents such as resume, status, planning, verification, handover, history lookup, infrastructure delivery, and full modernization coordination.
- `workflow-state-manager`: Use this when you want the current workflow state, active milestone, blockers, resumability, or the next safe stage.
- `modernization-orchestrator`: Use this when you already know the request is a multi-stage workflow request and you want the full lifecycle coordinated across multiple stages in the correct order.
- `github-history-investigator`: Use this when you need repository-history evidence such as branch divergence, commit history, or when a file or symbol changed.

### Delivery Specialists

- `infra-builder`: Use this when you want infrastructure deployed or configured on demand, such as a virtual host, a Pacemaker cluster, or an AWX environment on Podman.

### Stage Specialists

- `repository-analysis`: Use this for repository intake and architectural understanding.
- `modernization-evaluator`: Use this to compare the current repository state against local policies and identify delivery gaps.
- `milestone-planner`: Use this to turn design and evaluation inputs into bounded milestones.
- `milestone-implementer`: Use this to carry out one named milestone.
- `milestone-verifier`: Use this to decide pass or fail for one milestone and record evidence.
- `session-handover`: Use this to create a continuation-ready summary at the end of a working session.

## Available Prompts

These prompts are the user-facing entrypoints under `.github/prompts/`.

- `route-automation-task`
- `orchestrate-modernization`
- `resume-workflow`
- `check-workflow-status`
- `analyze-repository`
- `evaluate-modernization`
- `approve-design-inputs`
- `plan-milestones`
- `implement-milestone`
- `verify-milestone`
- `triage-failed-verification`
- `review-milestone-risk`
- `investigate-history`
- `build-infrastructure`
- `create-handover`

## Available Skills

Skills are not usually the thing a user invokes directly. They are the reusable procedures the agents follow.

### Analysis And Evaluation

- `repository-intake-analysis`
- `repository-policy-evaluation`

### Planning And Control

- `workflow-status-reporting`
- `design-approval-gate`
- `milestone-planning`
- `milestone-dependency-conflict-detector`

### Implementation And Validation

- `milestone-implementation`
- `implementation-debugging`
- `validation-cookbook`
- `rollback-recovery`

### Infrastructure Delivery

- `infrastructure-delivery-runbook`

### Verification And Review

- `milestone-verification`
- `milestone-review`
- `verification-failure-triage`

### Policy And Handover

- `policy-conformance-check`
- `policy-exception-handler`
- `session-handover`

## When To Use A Prompt, An Agent, Or Plain Chat

This is the most important practical distinction for users.

## Quick Decision Rule

If you only need one rule, use this one:

- start with `automation-task-router` when you are unsure who should own the request
- go directly to `modernization-orchestrator` when you already know you want full workflow coordination
- go directly to a narrow specialist when the request is clearly status-only, history-only, infrastructure-only, or a single known stage

Examples:

- "I need to continue work and I do not know what should run next." -> `automation-task-router`
- "Coordinate the workflow for this scope from the next safe stage." -> `modernization-orchestrator`
- "What is the current state and blocker?" -> `workflow-state-manager`
- "Show the commits on this branch that are not on main." -> `github-history-investigator`
- "Deploy AWX on Podman." -> `infra-builder`

### Use A Prompt When

Use a prompt when you want a guided entrypoint with a clear expected outcome.

Examples:

- use `orchestrate-modernization` when you want the workflow to coordinate multiple stages
- use `implement-milestone` only when the milestone is already `Ready` or has been explicitly routed back to implementation after failed verification
- use `investigate-history` when you want branch or commit evidence
- use `check-workflow-status` when you only want status and blockers
- use `build-infrastructure` when you want a deployment-oriented entrypoint for a host, cluster, or application platform

Prompts are the best default choice for most users because they encode the right intent and target agent for you.

### Use A Specific Agent When

Use a specific agent when you know exactly which specialist you want and you want to chat with that agent directly in the agent picker.

Examples:

- select `workflow-state-manager` and ask: "What is the current state of milestone M-003 and what is the next safe stage?"
- select `github-history-investigator` and ask: "Compare branch `feature/vault-cleanup` against `main` and show the commits unique to the branch."
- select `milestone-verifier` and ask: "Verify milestone M-007 using the existing implementation evidence."
- select `infra-builder` and ask: "Set up AWX on Podman for this environment and tell me what prerequisites are still missing."

Direct agent chat is appropriate when you already know the specialist you need.

### Use Plain Chat With An Agent Selected When

If you are already in a chat session with one of the custom agents selected, you can simply talk to that agent normally. You do not need a prompt every time.

Examples:

- with `automation-task-router` selected: "I need to resume work but I do not know the active milestone."
- with `modernization-orchestrator` selected: "Coordinate the workflow for the database role and stop if design approval is missing."
- with `repository-analysis` selected: "Analyze the inventories and roles for the Linux baseline scope."
- with `infra-builder` selected: "Build a two-node Pacemaker cluster and stop to ask me for any environment detail you cannot safely infer."

### Use `automation-task-router` If You Are Unsure

If you do not know which prompt or agent to choose, start with `automation-task-router`. That is the safest generic entrypoint.

`automation-task-router` may delegate to `modernization-orchestrator` when the request is really a multi-stage workflow request rather than a narrow status, history, infrastructure, or single-stage task.

## Recommended User Entry Patterns

### Pattern 1: I Do Not Know Where To Start

Use either:

- prompt: `route-automation-task`
- agent: `automation-task-router`

Example:

> I need to continue work on this repository, but I do not know the current stage.

Use this pattern when you want the system to decide whether the next step should go to `workflow-state-manager`, `modernization-orchestrator`, a stage specialist, `github-history-investigator`, or `infra-builder`.

### Pattern 2: I Want The Current Status Only

Use either:

- prompt: `check-workflow-status`
- agent: `workflow-state-manager`

Example:

> What is the active milestone, what is blocked, and what is the next safe stage?

### Pattern 3: I Want The Full Workflow Coordinated

Use either:

- prompt: `orchestrate-modernization`
- agent: `modernization-orchestrator`

Example:

> Coordinate modernization for the webserver scope from the current safe stage and stop if authoritative inputs are missing.

Use this pattern only when you already know the request belongs to the modernization lifecycle. If you are still deciding whether the task is status-only, history-only, infrastructure-only, or true multi-stage modernization work, use `automation-task-router` first.

### Pattern 4: I Need A Narrow Stage Specialist

Use the matching stage prompt or select the stage agent directly.

Examples:

- `analyze-repository` or `repository-analysis`
- `evaluate-modernization` or `modernization-evaluator`
- `plan-milestones` or `milestone-planner`
- `implement-milestone` or `milestone-implementer` after design approval, milestone readiness, and acceptance criteria are already established
- `verify-milestone` or `milestone-verifier`
- `create-handover` or `session-handover`

### Pattern 5: I Need History Or GitHub-Like Forensics

Use either:

- prompt: `investigate-history`
- agent: `github-history-investigator`

Examples:

- "Show when the inventory loader changed on `main`."
- "Compare branch `feature/role-split` against `main` and summarize the commits not yet merged."

### Pattern 6: Verification Failed And I Need Routing Help

Use either:

- prompt: `triage-failed-verification`
- agent: `milestone-verifier`

Example:

- "Triage the failed verification for milestone M-004 and tell me whether it should go back to implementation, planning, or evaluation."

### Pattern 7: I Need Infrastructure Built On Demand

Use either:

- prompt: `build-infrastructure`
- agent: `infra-builder`

Use this when the request is operational and delivery-oriented rather than milestone-oriented.

Examples:

- "Deploy AWX on Podman and validate that the core services start correctly."
- "Provision a virtual host for a new service and configure the baseline packages and runtime."
- "Set up a Pacemaker cluster and stop to ask me for any missing network, storage, or hostname inputs."

## Practical Examples

### Example: First Use In A Real Repository

1. Populate the local policy documents.
2. Populate or draft the design documents.
3. Start with `analyze-repository` if intake has not been done.
4. Then run `evaluate-modernization`.
5. Then run `plan-milestones`.
6. Then use `implement-milestone` and `verify-milestone` one milestone at a time.

### Example: Resume Interrupted Work

1. Use `resume-workflow` or talk to `workflow-state-manager`.
2. Review the active milestone, blockers, and next safe stage.
3. If you need multi-stage coordination, switch to `modernization-orchestrator`.

Example request:

> Resume the workflow for the SSH hardening scope and tell me what can safely run next.

### Example: Direct Specialist Chat

If you select `milestone-planner`, you can say:

> Plan bounded milestones for the inventory normalization effort using the current design documents and policy files.

If you select `session-handover`, you can say:

> Create a handover for milestone M-006 with current verification status and the next recommended action.

### Example: Broad Request Without Knowing The Surface

If you are not sure what to use, say this to `automation-task-router`:

> I need to check where we are, then verify the active milestone if verification is the next safe stage.

If the request is infrastructure-oriented instead, you can say:

> I need an AWX environment deployed on Podman, and I do not know whether I should use a prompt or a specialist agent.

## How Agents, Prompts, And Skills Work Together

The intended layering is:

- prompts are user entrypoints
- agents are specialists or coordinators
- skills are internal reusable procedures the agents follow

At the coordination layer, there are two different roles:

- `automation-task-router` is the outer routing layer that decides who should own the request
- `modernization-orchestrator` is the inner workflow-control layer for full modernization execution

That means these two agents are complementary rather than duplicates. The router chooses the right owner. The orchestrator runs the modernization lifecycle when that lifecycle is in fact the right owner.

In normal use:

1. the user invokes a prompt or selects an agent
2. the chosen agent reads the repository state and relevant documents
3. the agent uses the appropriate internal skills for repeatable procedures
4. the agent updates the appropriate artifacts under `docs/`

For `infra-builder`, the same rule applies except that the work may be deployment-oriented rather than milestone-oriented. Use it directly for on-demand infrastructure build tasks when you do not need the full modernization workflow.

You usually do not need to think about skills unless you are extending the package or debugging why an agent behaved a certain way.

## Documents You Should Populate Before Real Use

These files are the minimum practical setup for a real repository:

- `docs/policies/repository-best-practices.md`
- `docs/policies/naming-conventions.md`
- `docs/design/solution-design-document.md`
- `docs/design/migration-approach.md`
- `docs/verification/acceptance-criteria.md`
- `docs/milestones/index.md`
- `docs/milestones/status.yaml`

Important details:

- design documents now support approval metadata
- `docs/milestones/status.yaml` is the preferred machine-readable state source
- policy exceptions are recorded in `docs/policies/policy-exceptions.md`
- policy changes can be tracked in `docs/policies/policy-changelog.md`
- error routing and retry rules live in `docs/execution/error-routing.md` and `docs/execution/retry-policy.md`

## Where Output Goes

The package expects work products to be written into `docs/`.

- analysis updates `docs/intake/`
- evaluation updates `docs/intake/` or `docs/milestones/`
- planning updates `docs/milestones/`
- implementation updates repository files and `docs/execution/`
- verification updates `docs/verification/`
- handover updates `docs/handover/`

The handoff trail is recorded in `docs/handover/agents_handoff.md` when actual workflow sessions are being executed.

## Notes About This Repository Itself

This repository is the orchestration package, not the target repository.

That means:

- many documents are still framework-level templates
- policy files still need repository-specific substance in real use
- you should not treat placeholder milestone content as real work state
- setup or customization of this package itself does not need to be logged as workflow runtime work
- infrastructure-delivery requests may require environment-specific clarification before execution; do not assume hostnames, networks, storage, or access methods are known unless you provide them

## Recommended First Move

If you are using this package in a real repository and do not know where to begin:

1. populate the policy and design documents
2. use `check-workflow-status` if work already exists
3. otherwise start with `analyze-repository`
4. use `automation-task-router` whenever you are unsure which specialist to choose
