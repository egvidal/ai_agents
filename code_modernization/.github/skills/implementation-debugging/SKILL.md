---
name: implementation-debugging
description: 'Debug and repair a locally failing milestone implementation. Use when verification or targeted checks expose implementation defects that should be fixed without reopening planning.'
---

# Implementation Debugging

## When To Use

- verification fails because of a local implementation defect
- a targeted check exposes a scoped regression
- a milestone needs a repair within the same planned scope

## Inputs

- milestone definition
- implementation log
- verification report or failing check evidence
- relevant policy files under `docs/policies/`

## Procedure

1. Read the failing checks, defect details, and the currently implemented scope.
2. Distinguish between a local implementation bug and a design or planning defect.
3. If the issue is local to implementation, repair only the affected slice.
4. Rerun the same narrow checks that exposed the problem.
5. Update the implementation log and changelog with the repair actions.
6. If the issue is not local to implementation, route it back to evaluation or planning instead of forcing a fix.

## Required Output Sections

- Defect Summary
- Root Cause Classification
- Repair Applied
- Checks Rerun
- Remaining Risks
- Required Follow-up
