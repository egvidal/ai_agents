---
name: policy-conformance-check
description: 'Check a scope against all existing local policy files under docs/policies. Use for evaluation, planning, implementation, and review when policy application must be explicit.'
---

# Policy Conformance Check

## When To Use

- when evaluating repository state against local policies
- when planning or implementing a milestone that depends on policy rules
- when the workflow must record which policies were applied

## Inputs

- current scope or milestone
- all existing files under `docs/policies/`

## Procedure

1. Discover all existing policy files under `docs/policies/`.
2. Determine which of those policies apply to the current scope.
3. Compare the current or planned state to the applicable policies.
4. Record both policy conformance findings and missing policy coverage.
5. If no policy files exist, explicitly state that no local policies were available to apply.

## Required Output Sections

- Scope Reviewed
- Policy Files Applied
- Conformance Findings
- Missing Policy Coverage
- Recommended Follow-up
