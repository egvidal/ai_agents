---
name: "Provision Environment"
description: "Provision a planned environment using the selected implementations and update run-state artifacts for resumability."
agent: "Deployment Orchestrator"
argument-hint: "Run id, request file, topology file, implementation selection"
---
Provision the requested environment.

Required outputs:
- Confirm the plan and selected implementations.
- Execute only within the selected implementation boundaries.
- Update the resumable run-state artifact under `state/runs/`.
- Write execution evidence under `artifacts/runs/<run-id>/`.
- Stop and classify failures instead of guessing recovery steps.
