---
name: milestone-implementation
description: 'Implement a planned milestone safely and consistently. Use for milestone execution, scoped code changes, implementation logging, changelog updates, and pre-verification preparation.'
---

# Milestone Implementation

## When To Use

- implementing a planned milestone
- applying bounded repository or documentation changes
- updating implementation artifacts before verification
- executing milestone-scoped work in auto mode

Use this procedure only when the milestone is implementation-eligible from the current workflow state and the required design and acceptance inputs are already authoritative.

## Inputs

- current milestone state and supporting workflow artifacts
- milestone definition
- approved design inputs or explicitly accepted design proposals
- the approved primary coding language decision and any approved exceptions
- shared acceptance criteria
- all relevant existing policy files under `docs/policies/`

Use the `validation-cookbook` procedure to choose pre-verification checks.

## Procedure

1. Read the current milestone state, milestone goal, scope, dependencies, acceptance criteria, and verification plan.
2. Confirm the milestone is in `Ready` or has been explicitly routed back to implementation after failed verification.
3. Confirm the required design inputs are approved or explicitly accepted for downstream use.
4. Confirm the primary coding language for the milestone and whether any suitability warning or approved exception applies.
5. Stop and record the blocking gap if implementation authority, primary-language selection, acceptance criteria, or verification planning is incomplete.
6. Apply only the repository or documentation changes required for the named milestone and only in the primary coding language for code-producing changes unless an exception is approved.
7. Identify which policy files under `docs/policies/` apply to the milestone and record missing policy coverage if any exists.
8. Choose the narrowest sufficient pre-verification checks for the changed slice and record why they were selected.
9. Run those checks and capture evidence and limits.
10. If the resulting intermediate state is unsafe or misleading, use rollback or containment guidance and record the decision.
11. Create or update the detailed implementation log for the run.
12. Append a concise historical entry to `docs/execution/changelog.md`.
13. Leave milestone completion status untouched for the verifier.

## Required Output Sections

### Implementation Log

- Session Date
- Milestone ID
- Goal
- Inputs Reviewed
- Primary Language Decision Applied
- Changes Applied
- Exact Files Touched
- Commands Run
- Decisions And Deviations
- Blockers
- Pending Verification
- Validation Evidence
- Validation Limits
- Rollback Or Containment Notes
- Changelog Reference

### Changelog Entry

- Date
- Milestone ID
- Short Change Summary
- Session End Status
- Related Artifact References
