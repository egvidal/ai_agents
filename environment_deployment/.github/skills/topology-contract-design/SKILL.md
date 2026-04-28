---
name: topology-contract-design
description: 'Design a topology contract for a test environment. Use for host counts, container counts, network intent, inventory boundaries, and implementation mapping.'
argument-hint: 'Request artifact or topology goal'
user-invocable: true
---
# Topology Contract Design

## When To Use

- A request has been approved for planning.
- The environment needs a concrete topology and implementation map.

## Procedure

1. Read the request artifact.
2. Map each component to one of: Podman service, host-based node, VM-backed node, or external dependency.
3. Capture network intent, storage needs, inventory grouping, and validation entry points.
4. Use the [topology template](./assets/topology.yaml).
5. Save the topology under `specs/topologies/`.

## Expected Inputs

- Request artifact
- Host or runtime constraints

## Expected Outputs

- Topology definition
- Implementation mapping
- Declared validation surfaces
