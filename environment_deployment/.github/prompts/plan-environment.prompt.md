---
name: "Plan Environment"
description: "Take a natural-language environment or asset deployment request, create the required planning artifacts, and ask follow-up questions only when missing details block safe planning."
agent: "Deployment Orchestrator"
tools: [vscode_askQuestions]
argument-hint: "Plain-language deployment request, such as build an AWX instance ready for testing local playbooks"
---
Plan the requested test environment from the user's natural-language ask.

Required outputs:
- Create and populate the request artifact under `specs/requests/`.
- Create and populate the topology artifact under `specs/topologies/`.
- Create and populate the plan artifact under `plans/` based on `templates/plan/environment-plan.md`.
- Map each component to an implementation under `implementations/`.
- State whether Podman is suitable for each component and why.
- Ask concise follow-up questions only when a missing detail blocks safe planning.
- Identify validation entry points, teardown scope, and unresolved blockers before provisioning.
