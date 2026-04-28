---
name: request-packaging
description: 'Package a natural-language environment deployment request into a repeatable request artifact. Use when a user asks in plain language for a specific asset deployment, scope clarification is needed, or planning inputs must be normalized into request, topology, and plan artifacts.'
argument-hint: 'Request summary, target environment types, constraints'
user-invocable: true
---
# Request Packaging

## When To Use

- A user asks for a new disposable or repeatable environment.
- A user asks in plain language for a specific asset deployment and expects the agent to create the planning artifacts.
- The scope spans AWX, Pacemaker, Node.js, MongoDB, or supporting infrastructure.
- Inputs are incomplete and need to be normalized before planning.

## Procedure

1. Parse the user's request and extract the environment goal, required components, scale, lifetime, validation objective, and local integration clues.
2. Identify whether each component is Podman-suitable, host-based, or undecided.
3. Ask follow-up questions only for missing details that block safe planning, runtime selection, target selection, secret handling, or validation scope.
4. Populate the [request template](./assets/environment-request.md) with the extracted details and explicit assumptions.
5. Save the finished artifact under `specs/requests/` before planning begins.
6. Carry the normalized inputs forward into topology and plan artifacts.

## Expected Inputs

- Freeform request summary
- Environment lifetime and reset expectations
- Component list and integration targets

## Expected Outputs

- A normalized request artifact
- A topology-ready summary of the extracted requirements
- A list of unresolved blockers
- A first-pass packaging recommendation per component
