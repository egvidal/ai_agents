---
name: design-approval-gate
description: 'Determine whether solution-design and migration-approach documents are approved for planning and downstream workflow use. Use when planning, orchestration, or evaluation depends on design authority.'
---

# Design Approval Gate

## When To Use

- before planning milestones from design inputs
- when orchestration must determine whether later stages are blocked by missing design approval
- when evaluation drafts design proposals that are not yet authoritative

## Inputs

- `docs/design/solution-design-document.md`
- `docs/design/migration-approach.md`
- any explicit user acceptance recorded in milestone or handover artifacts

## Procedure

1. Read the approval metadata from both design artifacts.
2. Treat `Approved` as authoritative.
3. Treat `Conditionally Approved` as usable only within the constraints recorded in approval notes.
4. Treat `Proposed` as non-authoritative unless the user or repository owners have explicitly accepted it for planning in a current artifact.
5. If the documents disagree on approval posture, record the mismatch and block downstream stages that need aligned design intent.

## Required Output Sections

- Design Inputs Reviewed
- Approval Status
- Approval Source Notes
- Planning Eligibility
- Constraints On Use
- Required Follow-up