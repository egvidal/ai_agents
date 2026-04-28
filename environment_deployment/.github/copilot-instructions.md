# Environment Deployment Workspace Instructions

This workspace exists to plan, provision, validate, troubleshoot, and tear down disposable or repeatable test environments.

## Operating Model

- Treat `.github/` as the orchestration control plane. Put always-on behavior, agent definitions, prompts, and skills here.
- Treat `implementations/` as the environment implementation plane. Put topology definitions, inventories, container assets, host automation, health checks, and teardown logic there.
- Keep orchestration logic generic and resumable. Keep environment-specific behavior behind versioned implementation contracts.
- Treat a natural-language deployment request as sufficient to start planning. The orchestrator should extract the request, create the required planning artifacts, and only ask follow-up questions when a missing detail blocks a safe or concrete decision.
- Prefer Podman for AWX and service workloads when the workload does not require kernel-level clustering, nested virtualization, or unsupported networking primitives.
- Do not default to VMs when rootless or rootful Podman can satisfy the lifecycle, isolation, and repeatability requirements.
- For Pacemaker, assume Podman is insufficient for production-like cluster behavior unless the user explicitly asks for a limited containerized experiment. Favor host-based or VM-based nodes.

## Safety Rules

- Never execute provisioning or teardown against undeclared targets. Require an explicit environment spec and target identifier.
- Require a plan artifact before changing infrastructure.
- Require a validation artifact before marking an environment ready.
- Require an explicit teardown scope before destructive actions.
- Ask concise clarification questions only for details that block safe planning, implementation selection, secret handling, target selection, or validation scope.
- Secrets must never be written into prompts, docs, example inventories, or generated logs.
- Store credentials only in approved secret stores or local ignored overlays referenced by path.
- Prefer idempotent automation and resumable checkpoints over imperative one-off shell sequences.

## Auditability And Resumability

- Every workflow should produce or update: request, plan, topology, execution record, validation record, and teardown record artifacts.
- Write machine-readable state under `state/` and human-readable summaries under `docs/` or `artifacts/`.
- When a run fails, classify the failure as one of: input/design defect, dependency/platform defect, provisioning execution defect, validation defect.
- Resume from the latest successful checkpoint instead of restarting blindly.
- During intake, capture assumptions explicitly in the request and plan artifacts instead of leaving them only in chat.

## Implementation Boundaries

- Orchestrators may select implementations, gather inputs, validate contracts, and route failures.
- Leaf agents may only modify files or run tooling inside their bounded implementation area.
- Environment-specific implementations must expose clear inputs, outputs, prerequisites, validation commands, and teardown commands.
- Health checks belong with the implementation they validate, but the orchestration workflow decides when to run them and how to interpret results.

## Expected Repository Conventions

- Topology definitions live under `specs/topologies/`.
- Plan artifacts live under `plans/`.
- Inventories and host group data live under `implementations/*/inventory/`.
- Secret references live under `specs/secrets/` as templates or pointer docs only. Real secret material must stay out of git.
- Health checks live under `implementations/*/checks/`.
- Execution evidence lives under `artifacts/runs/<run-id>/`.
- Resumable run state lives under `state/runs/<run-id>/`.

## Collaboration Rules

- Be opinionated about defaults. If more than one deployment model is viable, recommend one and record the rejected alternatives.
- Keep leaf agents specialized. Do not merge planning, provisioning, and troubleshooting into one broad agent unless the task is trivial.
- When a component cannot use Podman safely or realistically, explain the blocker and route to the next-best deployment model.
- Do not fabricate runtime logs, inventories, credentials, or validation results.
- When a user asks for a specific asset deployment in plain language, create or update the request, topology, and plan artifacts automatically before asking the user to do any repository bookkeeping.
