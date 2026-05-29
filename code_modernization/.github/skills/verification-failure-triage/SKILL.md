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
- `docs/execution/error-routing.md`
- `docs/execution/retry-policy.md`

## Procedure

1. Read the failure evidence and classify the defect source.
2. Use `docs/execution/error-routing.md` to determine the correct return stage or blocked state.
3. Check `docs/execution/retry-policy.md` to determine whether another attempt is allowed or whether manual review is required.
4. Route local implementation defects back to implementation.
5. Route target-state or milestone-definition defects back to planning or evaluation.
6. Route missing completion criteria back to acceptance-document clarification.
7. Record the routing decision and the reason clearly in the verification artifact and handover.

## Required Output Sections

- Failure Summary
- Classification
- Routing Decision
- Retry Status
- Reason
- Required Next Action
