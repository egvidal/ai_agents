# Environment Deployment Agent Workspace

This workspace is a Copilot-oriented control plane for planning, provisioning, validating, troubleshooting, and tearing down disposable or repeatable test environments.

Start with [docs/blueprint.md](docs/blueprint.md) for the opinionated design.

## Layout

- `.github/` holds the always-on instruction model plus custom agents, prompts, skills, and file-scoped instructions.
- `implementations/` holds environment-specific deployment contracts and validation surfaces.
- `specs/` holds requests, topology definitions, and secret reference models.
- `templates/` holds the human-readable and machine-readable artifacts each run should maintain.
- `state/` holds resumable run checkpoints.
- `artifacts/` holds execution evidence and validation outputs.

## Default Position

- Use Podman first for AWX and service workloads when the workload does not need kernel clustering semantics.
- Use host-based or VM-based nodes for Pacemaker cluster testing.
- Treat orchestration logic and implementation logic as separate layers with explicit contracts.

## Deploy A Specific Asset

You should be able to start with a plain-language deployment ask. The agent is responsible for turning that ask into the required planning artifacts.

Example asks:

- "Build an AWX instance ready for testing Ansible playbooks which live locally on this laptop."
- "Deploy a Node.js API and a MongoDB backend for short-lived integration testing."
- "Stand up a Pacemaker cluster suitable for failover validation."

Expected behavior:

1. The orchestrator extracts the known details from the user's request.
2. It creates or updates the request artifact in `specs/requests/`.
3. It creates or updates the topology artifact in `specs/topologies/`.
4. It creates or updates the plan artifact in `plans/` based on `templates/plan/environment-plan.md`.
5. It asks concise follow-up questions only if a missing detail blocks safe planning, implementation selection, secret handling, target selection, or validation scope.
6. It records assumptions explicitly in the artifacts instead of leaving them only in chat.

The user should not have to fill out the request, topology, or plan templates manually for a normal asset deployment request.

Recommended examples:

- AWX: use `implementations/awx-podman/` unless you explicitly need Kubernetes operator parity.
- Node.js: use `implementations/nodejs-podman/` by default.
- MongoDB: use `implementations/mongodb-podman/` by default for standalone or small replica-set labs.
- Pacemaker: use `implementations/pacemaker-host/` and do not default to Podman for cluster-behavior testing.

If you are driving the workflow through Copilot prompts, start with `/Deploy Specific Asset` or `/Plan Environment`, then continue with `/Provision Environment`, `/Validate Environment`, `/Troubleshoot Environment`, and `/Teardown Environment` as needed.
