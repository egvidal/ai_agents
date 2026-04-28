# Pacemaker Host Implementation

## Default Position

- Do not treat Podman as the default deployment model for Pacemaker.
- Use host-based or VM-based multi-node environments.

## Why This Lives Here

- Pacemaker validation depends on host identity, quorum, fencing, network timing, and failure semantics.
- That makes this an implementation contract for real hosts or VM-backed nodes.

## Expected Contents

- `inventory/` for node groups and cluster roles.
- `checks/` for quorum, resource placement, and fencing validation.
- `provisioning/` for host bootstrap and cluster configuration logic.
- `teardown/` for cluster-safe cleanup logic.

## Validation Guidance

- Confirm all nodes join the cluster.
- Confirm quorum is stable.
- Confirm target resources start and relocate as expected.
- Confirm fencing configuration is valid when fencing is in scope.

## Podman Position

- Podman is acceptable only for helper services around the cluster. It is not the right place to validate Pacemaker behavior itself.
