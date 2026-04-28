---
name: failure-routing
description: 'Route environment deployment failures to the right next action. Use for differentiating bad inputs, design defects, dependency issues, provisioning failures, and validation failures.'
argument-hint: 'Run id, error, or failed checkpoint'
user-invocable: true
---
# Failure Routing

## When To Use

- A provisioning or validation step fails.
- The next action is unclear.

## Procedure

1. Identify the failed stage: request, planning, provisioning, validation, or teardown.
2. Classify the failure using the [decision tree](./assets/failure-decision-tree.md).
3. Route to exactly one next hop: fix request, fix topology, fix implementation, fix dependency, rerun validation, or tear down.
4. Record the classification in the run-state artifact.

## Expected Inputs

- Failed command, check, or checkpoint
- Relevant request, topology, or implementation references

## Expected Outputs

- Failure class
- Owning artifact or implementation
- Recommended next bounded action
