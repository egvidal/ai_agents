---
name: host-cluster-deployment
description: 'Plan host-based or VM-based cluster deployments. Use for Pacemaker, fencing prerequisites, quorum, storage mounts, and node identity requirements.'
argument-hint: 'Cluster implementation or host-backed environment goal'
user-invocable: true
---
# Host Cluster Deployment

## When To Use

- The component needs host semantics that Podman cannot provide safely.
- The environment includes Pacemaker or another cluster manager that depends on node identity and fencing.

## Procedure

1. Confirm the cluster node count, network identity, storage layout, and fencing approach.
2. Decide whether bare metal or VM-backed nodes are the best fit.
3. Document the deployment contract using the [host contract](./assets/host-contract.md).
4. Place inventories and checks under the implementation folder.
5. Record failure checkpoints for bootstrap, quorum, resource placement, and fencing.

## Expected Inputs

- Topology contract
- Available host or VM capacity

## Expected Outputs

- Host deployment model
- Inventory boundary
- Cluster validation plan
