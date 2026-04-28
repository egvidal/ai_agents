---
name: validation-and-evidence
description: 'Validate an environment and collect audit evidence. Use for readiness checks, smoke tests, cluster health checks, service health, and evidence capture.'
argument-hint: 'Run id or environment identifier'
user-invocable: true
---
# Validation And Evidence

## When To Use

- Provisioning is complete or partially complete.
- A user needs a readiness decision or a failure classification.

## Procedure

1. Run the narrowest implementation-local checks first.
2. Expand to cross-component integration checks only after local checks pass.
3. Write results using the [validation report template](./assets/validation-report.md).
4. Save evidence under `artifacts/runs/<run-id>/validation/`.
5. Update state to `ready`, `degraded`, `failed-validation`, or `blocked`.

## Expected Inputs

- Run id
- Topology and implementation references

## Expected Outputs

- Validation report
- Readiness state
- Failure routing recommendation
