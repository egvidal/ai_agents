---
name: session-handover
description: 'Create a session handover for governed workflow execution. Use to summarize current state, verification status, blockers, next actions, and key references for resumption.'
---

# Session Handover

## When To Use

- when pausing or ending a working session
- when another developer or agent must continue the workflow
- when preserving milestone and verification context

## Inputs

- latest milestone artifact
- latest implementation log
- latest verification artifact
- latest routing or retry decision when verification failed or the milestone is blocked

## Procedure

1. Identify the active milestone and the latest workflow state.
2. Summarize completed work from the current session only.
3. Record the current verification status, routing decision, retry status, and any blockers or risks.
4. State the next recommended action and next safe stage clearly.
5. Reference the artifacts needed for fast resumption.

## Required Output Sections

- Current State
- Completed Since Last Handover
- Verification Status
- Open Risks
- Retry Status
- Next Action
- Key References
