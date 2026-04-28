# Environment Deployment Blueprint

## 1. Recommended High-Level Architecture

Use a two-plane design.

- Control plane: `.github/` plus `specs/`, `templates/`, `state/`, and `artifacts/`.
- Implementation plane: `implementations/`.

Default operating model:

- One parent orchestrator owns lifecycle routing.
- A plain-language deployment request is enough to begin intake.
- Narrow leaf agents own planning, Podman service packaging, host-cluster provisioning, validation, and teardown.
- Requests and topology definitions are the control boundary between intent and execution.
- Implementations expose contracts. Orchestration selects them but does not embed their internal logic.
- Each run has a stable run id and writes resumable checkpoints plus evidence.

Default data flow:

1. Accept a natural-language deployment request.
2. Normalize it into a request under `specs/requests/`.
3. Translate it into a topology under `specs/topologies/`.
4. Write a plan artifact that captures implementation selection, assumptions, validation scope, and blockers.
5. Map components to implementation folders under `implementations/`.
6. Execute provisioning while updating `state/runs/<run-id>/run-state.json`.
7. Save evidence under `artifacts/runs/<run-id>/`.
8. Mark the environment ready only after implementation-local and integration validation succeed.

Recommended control boundaries:

- Always-on instruction: workspace-wide safety, auditability, resumability, and Podman-first policy.
- File-scoped instructions: implementation contract rules only for `implementations/**`.
- Agents: bounded roles with tool restrictions.
- Prompts: operator entry points for common lifecycle actions.
- Skills: reusable multi-step packaging, topology, validation, and failure-routing workflows.

## 2. Proposed Folder Structure

```text
.
|-- .github/
|   |-- copilot-instructions.md
|   |-- instructions/
|   |   `-- implementation-contract.instructions.md
|   |-- agents/
|   |   |-- deployment-orchestrator.agent.md
|   |   |-- request-intake-planner.agent.md
|   |   |-- topology-planner.agent.md
|   |   |-- podman-service-builder.agent.md
|   |   |-- host-cluster-provisioner.agent.md
|   |   |-- validation-investigator.agent.md
|   |   `-- teardown-controller.agent.md
|   |-- prompts/
|   |   |-- deploy-specific-asset.prompt.md
|   |   |-- plan-environment.prompt.md
|   |   |-- provision-environment.prompt.md
|   |   |-- validate-environment.prompt.md
|   |   |-- troubleshoot-environment.prompt.md
|   |   `-- teardown-environment.prompt.md
|   `-- skills/
|       |-- request-packaging/
|       |-- topology-contract-design/
|       |-- podman-implementation-planning/
|       |-- host-cluster-deployment/
|       |-- validation-and-evidence/
|       `-- failure-routing/
|-- docs/
|   `-- blueprint.md
|-- implementations/
|   |-- awx-podman/
|   |-- pacemaker-host/
|   |-- nodejs-podman/
|   |-- mongodb-podman/
|   `-- supporting-infra/
|-- plans/
|-- specs/
|   |-- requests/
|   |-- topologies/
|   `-- secrets/
|-- templates/
|   |-- request/
|   |-- plan/
|   |-- topology/
|   |-- validation/
|   |-- run/
|   `-- teardown/
|-- state/
`-- artifacts/
```

Default placement rules:

- Secrets: `specs/secrets/` for schemas and pointers only, plus ignored `specs/secrets/local/` for local material.
- Inventories: `implementations/<name>/inventory/`.
- Health checks: `implementations/<name>/checks/`.
- Plan definitions: `plans/`.
- Topology definitions: `specs/topologies/`.
- Runtime evidence: `artifacts/runs/<run-id>/`.
- Resumable state: `state/runs/<run-id>/`.

## 3. Proposed AGENTS/Instruction Strategy

Recommendation: use `.github/copilot-instructions.md` as the single root instruction file and do not create a root `AGENTS.md`.

Why this is the default:

- It matches the VS Code/Copilot-first goal directly.
- It avoids split authority between two root instruction systems.
- It keeps the global rules small and durable.

Use each primitive this way:

- Always-on instruction: only workspace-wide rules that should apply everywhere.
- File instruction: only for `implementations/**`, where environment-specific work needs stronger contract discipline.
- Custom agent: only when a role needs context isolation, tool restrictions, or a bounded output contract.
- Prompt: only for operator-facing entry points such as plan, provision, validate, troubleshoot, and tear down.
- Skill: only for reusable multi-step workflows that benefit from templates or checklists.

## 4. Proposed Custom Agents With Responsibilities, Tools, And Boundaries

`Deployment Orchestrator`

- Responsibility: parent lifecycle controller.
- Tools: read, search, edit, execute, todo, agent, `vscode_askQuestions`.
- Boundary: selects and routes work; does not absorb specialized implementation logic.

`Request Intake Planner`

- Responsibility: turn a plain-language deployment ask into request, topology, and plan artifacts.
- Tools: read, search, edit, `vscode_askQuestions`.
- Boundary: does not provision or validate runtime assets.

`Topology Planner`

- Responsibility: convert a request into topology, packaging choice, and implementation mapping.
- Tools: read, search, edit.
- Boundary: no command execution.

`Podman Service Builder`

- Responsibility: Podman-first implementation design and provisioning surfaces for AWX, Node.js, MongoDB, and supporting services.
- Tools: read, search, edit, execute.
- Boundary: no cluster-logic shortcuts for Pacemaker.

`Host Cluster Provisioner`

- Responsibility: host-based or VM-based deployments for Pacemaker and other host-semantic systems.
- Tools: read, search, edit, execute.
- Boundary: no container-first compromises that invalidate cluster behavior.

`Validation Investigator`

- Responsibility: readiness checks, evidence capture, and failure classification.
- Tools: read, search, edit, execute.
- Boundary: does not re-architect the environment during validation.

`Teardown Controller`

- Responsibility: scoped deprovisioning and cleanup reporting.
- Tools: read, search, edit, execute.
- Boundary: requires explicit scope and preserves evidence by default.

## 5. Proposed Prompts With Example Trigger Wording

`/Plan Environment`

- Trigger wording: "Plan a disposable AWX plus MongoDB lab" or "Build an AWX instance ready for testing local playbooks".

`/Deploy Specific Asset`

- Trigger wording: "Build an AWX instance ready for testing Ansible playbooks which live locally on this laptop" or "Deploy a MongoDB server for local integration testing".

`/Provision Environment`

- Trigger wording: "Provision run lab-awx-001 from the approved topology".

`/Validate Environment`

- Trigger wording: "Validate run lab-node-mongo-002" or "Check whether the Pacemaker lab is ready".

`/Troubleshoot Environment`

- Trigger wording: "Troubleshoot why MongoDB health checks failed" or "Route this AWX provisioning failure".

`/Teardown Environment`

- Trigger wording: "Tear down run pacemaker-ci-004 but keep evidence".

## 6. Proposed Skills With Responsibilities And Expected Inputs/Outputs

`request-packaging`

- Responsibility: normalize freeform asks into request, topology-ready, and plan-ready inputs.
- Inputs: environment purpose, components, lifetime, validation goal.
- Outputs: request artifact plus missing prerequisites.

`topology-contract-design`

- Responsibility: map request to concrete topology and implementation selections.
- Inputs: request artifact, runtime constraints.
- Outputs: topology contract and validation surfaces.

`podman-implementation-planning`

- Responsibility: define Podman packaging and health checks.
- Inputs: topology contract, target service stack.
- Outputs: service contract checklist and packaging recommendation.

`host-cluster-deployment`

- Responsibility: define host or VM-based cluster deployment contracts.
- Inputs: topology contract, host capacity.
- Outputs: host contract and cluster validation plan.

`validation-and-evidence`

- Responsibility: collect readiness evidence and set environment state.
- Inputs: run id, implementation references.
- Outputs: validation report and readiness decision.

`failure-routing`

- Responsibility: classify failures and choose the next bounded action.
- Inputs: failed checkpoint, error, relevant artifacts.
- Outputs: failure class, owner, next hop.

## 7. Proposed Docs/Artifacts And What Each One Is For

Versioned docs and templates:

- `docs/blueprint.md`: primary operating model for the workspace.
- `templates/request/environment-request.md`: normalized planning input.
- `templates/plan/environment-plan.md`: approved plan structure before provisioning.
- `templates/topology/topology.yaml`: canonical topology definition format.
- `templates/validation/validation-report.md`: readiness and evidence summary.
- `templates/run/run-state.json`: resumable machine-readable run state.
- `templates/teardown/teardown-report.md`: teardown evidence and residual cleanup record.

Runtime-maintained artifacts:

- `specs/requests/<request-id>.md`: approved request definition.
- `specs/topologies/<environment-id>.yaml`: topology and packaging decisions.
- `plans/<plan-id>.md` or another chosen versioned plan path: implementation selection, assumptions, blockers, and validation scope.
- `specs/secrets/*.example.yaml`: secret reference contracts only.
- `state/runs/<run-id>/run-state.json`: stage, checkpoint, failure class, selected implementations.
- `artifacts/runs/<run-id>/provisioning/`: command outputs, summaries, generated inventory snapshots when safe.
- `artifacts/runs/<run-id>/validation/`: health-check results and readiness evidence.
- `artifacts/runs/<run-id>/teardown/`: cleanup report and preserved resource list.

## 8. Recommended Workflow Stages And State Transitions

Recommended states:

1. `requested`
2. `planned`
3. `approved-for-provisioning`
4. `provisioning`
5. `provisioned`
6. `validating`
7. `ready`
8. `degraded`
9. `failed-provisioning`
10. `failed-validation`
11. `teardown-requested`
12. `tearing-down`
13. `torn-down`
14. `blocked`

Routing rules:

- `requested -> planned` only after request packaging, topology selection, and plan artifact creation complete.
- `planned -> approved-for-provisioning` only after prerequisites, packaging decisions, and teardown intent are explicit.
- `approved-for-provisioning -> provisioning` when a run id is created.
- `provisioning -> failed-provisioning` when implementation logic fails despite valid inputs.
- `provisioning -> blocked` when host capacity, images, network, or credentials are unavailable.
- `provisioned -> validating` once provisioning checkpoints are complete.
- `validating -> ready` only after local and integration checks pass.
- `validating -> failed-validation` when readiness checks fail after successful provisioning.
- Any failed state -> `blocked` when the correct next action depends on missing external prerequisites.
- Any non-terminal state -> `teardown-requested` when the environment is no longer needed.

Failure routing guidance:

- Provisioning failures that come from bad inputs or unrealistic topology go back to request/topology artifacts.
- Provisioning failures with valid inputs go to the owning implementation.
- Validation failures stay in the validation lane until the owning implementation or dependency is identified.

## 9. Podman-First Deployment Strategy By Environment Type

AWX

- Recommendation: Podman is suitable for disposable single-host labs and should be the default packaging/runtime choice here.
- Default model: rootful Podman with a small multi-container stack, explicit named volumes, and systemd/Quadlet lifecycle control.
- Why: AWX is service-heavy but not cluster-kernel-heavy in this lab context.
- Intake note: when the user mentions local playbooks on the laptop, the plan should clarify whether the playbooks are bind-mounted, copied into the environment, or synced through a workspace path.
- Escalation path: if operator parity, Kubernetes-specific behavior, or advanced scale testing matters, move to a lightweight k3s-based AWX operator deployment.

Pacemaker

- Recommendation: Podman is partially suitable at best and should not be the default for Pacemaker validation.
- Default model: host-based or VM-based multi-node deployment.
- Why: Pacemaker and Corosync rely on node identity, quorum, timing, fencing, storage, and failure semantics that container packaging does not faithfully reproduce.
- Acceptable Podman use: helper services around the cluster, not the cluster behavior itself.

Node.js

- Recommendation: Podman is suitable and should be the default.
- Default model: rootless Podman for normal application tests, rootful only if network or device requirements force it.
- Why: good fit for disposable, repeatable application runtimes with simple health endpoints.

MongoDB

- Recommendation: Podman is suitable for standalone or small replica-set integration labs and should be the default unless storage semantics are the thing being tested.
- Default model: one or more Podman containers with named volumes and explicit replica-set bootstrap logic.
- Escalation path: if storage driver behavior, kernel tuning, or production-like node isolation matters, move to VM-backed nodes.

Supporting Infrastructure

- Recommendation: Podman is the default for proxies, DNS stubs, utility APIs, test harness services, and lightweight message brokers.
- Default model: Podman network plus Quadlet-managed services.
- Exception: move to host-based services when privileged networking, kernel modules, or low-level routing behavior is the test target.

## 10. Risks, Tradeoffs, And Open Design Questions

Risks:

- AWX in Podman is excellent for disposable labs but not a perfect stand-in for operator-managed Kubernetes deployments.
- Pacemaker realism drops sharply if you force it into containers.
- Mixed host plus container labs need strong inventory boundaries or troubleshooting becomes ambiguous.
- Auditability fails if run artifacts are optional rather than required.

Tradeoffs:

- Podman improves repeatability and speed, but host realism still wins for cluster semantics.
- Specialized leaf agents reduce drift, but they require clearer artifact contracts.
- Storing resumable run state increases process discipline, but it is what makes interrupted runs recoverable.

Open design questions:

- Should AWX labs optimize for single-host speed or operator parity by default?
- Which secret backend will own runtime credentials: Vault, 1Password CLI, environment injection, or another approved store?
- Will VM-backed Pacemaker nodes be created by an external substrate, or should this workspace also own that substrate provisioning layer?
- Which validation checks are mandatory gates versus advisory smoke tests for each environment class?
