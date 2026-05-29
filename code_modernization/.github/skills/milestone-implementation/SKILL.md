---
name: milestone-implementation
description: 'Implement a planned modernization milestone safely and consistently. Use for milestone execution, scoped code changes, implementation logging, changelog updates, and pre-verification preparation.'
---

# Milestone Implementation

## When To Use

- implementing a planned milestone
- applying bounded repository or documentation changes
- updating implementation artifacts before verification
- executing milestone-scoped work in auto mode

## Inputs

- milestone definition
- approved design inputs or explicitly accepted design proposals
- shared acceptance criteria
- all relevant existing policy files under `docs/policies/`

Use the `ansible-validation-cookbook` procedure to choose pre-verification checks.

## Procedure

1. Read the milestone goal, scope, dependencies, acceptance criteria, and verification plan.
2. Identify which policy files under `docs/policies/` apply to the milestone and record missing policy coverage if any exists.
3. Apply only the repository or documentation changes required for the named milestone.
4. Choose the narrowest sufficient pre-verification checks for the changed slice and record why they were selected.
5. Run those checks and capture evidence and limits.
6. If the resulting intermediate state is unsafe or misleading, use rollback or containment guidance and record the decision.
7. Create or update the detailed implementation log for the run.
8. Append a concise historical entry to `docs/execution/changelog.md`.
9. Leave milestone completion status untouched for the verifier.

## Required Output Sections

### Implementation Log

- Session Date
- Milestone ID
- Goal
- Inputs Reviewed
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
