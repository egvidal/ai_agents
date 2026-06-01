---
name: rollback-recovery
description: 'Contain, back out, or safely pause partially completed modernization work when implementation or local validation leaves an unsafe intermediate state.'
---

# Rollback Recovery

## When To Use

- when implementation leaves an unsafe intermediate state
- when local validation fails after changes have been applied
- when a session must pause while partially applied work still needs containment notes

## Inputs

- milestone definition
- implementation log
- changed files
- local validation results

## Procedure

1. Determine whether the current intermediate state is safe to leave for later verification.
2. If unsafe, contain or back out the smallest necessary slice.
3. If full rollback is not appropriate, document the exact residual state and blocker.
4. Record the rollback or containment decision in implementation and handover artifacts.

## Required Output Sections

- Trigger For Recovery
- Containment Or Rollback Decision
- Files Affected
- Residual Risk
- Required Follow-up