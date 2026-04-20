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

## Procedure

1. Read the milestone goal, scope, dependencies, acceptance criteria, and verification plan.
2. Identify which policy files under `docs/policies/` apply to the milestone and record missing policy coverage if any exists.
3. Apply only the repository or documentation changes required for the named milestone.
4. Run the narrowest available local checks that can catch obvious implementation defects before formal verification.
5. Create or update the detailed implementation log for the run.
6. Append a concise historical entry to `docs/execution/changelog.md`.
7. Leave milestone completion status untouched for the verifier.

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
- Changelog Reference

### Changelog Entry

- Date
- Milestone ID
- Short Change Summary
- Session End Status
- Related Artifact References
