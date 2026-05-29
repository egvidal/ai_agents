# Error Routing

Use this document to classify verification failures and route work back to the correct workflow stage.

## Classification Rules

### Local Implementation Defect

- Description: The target state is correct, but the applied changes are locally incorrect or incomplete.
- Return Stage: `Implement`
- Required Updates: verification report, milestone index, implementation follow-up, handover
- State Handling: set milestone to `Failed Verification`

### Planning Defect

- Description: The milestone definition, dependencies, scope, or acceptance criteria are incomplete or inconsistent.
- Return Stage: `Plan`
- Required Updates: verification report, milestone index, planning follow-up, handover
- State Handling: set milestone to `Failed Verification` until replanning moves it back to `Ready`

### Evaluation Or Design Defect

- Description: The assumed target state or design basis is wrong, incomplete, or not approved for use.
- Return Stage: `Evaluate` or `Plan`, depending on the source of the defect
- Required Updates: verification report, milestone index, evaluation or planning follow-up, handover
- State Handling: set milestone to `Failed Verification`

### Missing Acceptance Input

- Description: Required completion rules or evidence expectations were never defined clearly enough to decide pass or fail.
- Return Stage: acceptance clarification before further implementation or verification
- Required Updates: verification report, handover, acceptance-criteria follow-up
- State Handling: do not mark the milestone `Completed`

### Environment Or Tool Failure

- Description: The verification result is blocked by missing tooling, broken environment, or unavailable test preconditions rather than by the milestone content alone.
- Return Stage: `Blocked` handling or environment repair before verification resumes
- Required Updates: verification report, milestone notes, handover
- State Handling: set milestone to `Blocked` when the failure is external to the milestone implementation

## Routing Procedure

1. Classify the failure using the categories above.
2. Record the reason and supporting evidence in the verification report.
3. Update the milestone index and status artifact consistently.
4. State the next required stage and artifact update in the handover.
