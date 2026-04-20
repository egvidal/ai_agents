---
name: verification-failure-triage
description: 'Triage a failed milestone verification and route it correctly. Use when deciding whether failure returns to implementation, planning, evaluation, or is blocked by missing acceptance inputs.'
---

# Verification Failure Triage

## When To Use

- verification fails and the next routing decision is unclear
- a milestone needs to be sent back to the right earlier stage
- the workflow must distinguish local defects from design or acceptance problems

## Inputs

- verification report
- milestone definition
- implementation log
- shared acceptance criteria

## Procedure

1. Read the failure evidence and classify the defect source.
2. Decide whether the failure is caused by local implementation, planning gaps, evaluation/design flaws, or missing acceptance inputs.
3. Route local implementation defects back to implementation.
4. Route target-state or milestone-definition defects back to planning or evaluation.
5. Route missing completion criteria back to acceptance-document clarification.
6. Record the routing decision and the reason clearly in the verification artifact and handover.

## Required Output Sections

- Failure Summary
- Classification
- Routing Decision
- Reason
- Required Next Action
