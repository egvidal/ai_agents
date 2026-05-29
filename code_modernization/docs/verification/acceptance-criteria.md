# Acceptance Criteria

## Shared Rules

These rules apply to every milestone unless the milestone defines stricter requirements.

1. The implemented change matches the milestone goal and scope.
2. The local policy documents are respected.
3. The required checks for the changed slice pass.
4. Evidence is recorded in a verification artifact.
5. The milestone index is updated only by verification.

## Required Evidence

Document the evidence types expected for completion, such as lint results, syntax validation, targeted tests, review notes, or documented conformance checks.

Preferred evidence types for Ansible modernization include:

- `ansible-lint` for the changed slice when lint-covered automation code changed
- syntax validation for touched playbooks, role entrypoints, or include structures
- inventory validation when inventories, group vars, host vars, or inventory-dependent behavior changed
- targeted tests for bounded automation paths when runnable targeted checks exist
- policy conformance review when executable checks are unavailable or the change is primarily structural or documentary

Each verification artifact should state:

1. which checks were selected
2. why those checks were sufficient for the changed slice
3. what evidence was captured
4. what validation limits remain, if any

## Failure Handling

Document how to classify local implementation defects versus planning or design defects.

At minimum, verification should classify failures as one of:

- local implementation defect
- planning defect
- evaluation or design defect
- missing acceptance input
- environment or tool failure
