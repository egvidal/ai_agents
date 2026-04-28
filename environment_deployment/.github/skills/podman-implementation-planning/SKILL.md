---
name: podman-implementation-planning
description: 'Plan Podman-first implementations for AWX, Node.js, MongoDB, and supporting services. Use for Containerfiles, Quadlets, podman-compose, volumes, and health checks.'
argument-hint: 'Implementation name or service stack'
user-invocable: true
---
# Podman Implementation Planning

## When To Use

- The selected component is suitable for Podman.
- The environment needs container packaging, lifecycle control, or health checks.

## Procedure

1. Decide whether the service should run as a single container, a small multi-container stack, or a systemd-managed Quadlet set.
2. Record required host prerequisites: rootless vs rootful, network ports, volumes, SELinux posture, and restart behavior.
3. Define health checks that prove readiness, not just process existence.
4. Capture the result using the [service contract checklist](./assets/service-contract.md).
5. Place the implementation assets under the relevant `implementations/*` folder.

## Expected Inputs

- Topology contract
- Selected service implementation

## Expected Outputs

- Podman packaging plan
- Runtime prerequisites
- Health check plan
