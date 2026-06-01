---
name: milestone-planning
description: 'Plan milestones from design and evaluation inputs. Use for milestone decomposition, dependency handling, acceptance criteria definition, and verification-ready planning.'
---

# Milestone Planning

## When To Use

- turning approved or explicitly accepted design inputs into milestone plans
- decomposing planned work into bounded implementation slices
- defining dependencies, target files, acceptance criteria, and verification steps
- updating milestone artifacts before implementation begins

## Inputs

- approved solution design inputs or explicitly accepted design proposals
- evaluation artifacts
- shared acceptance criteria
- current milestone index and milestone documents
- all relevant existing policy files under `docs/policies/`

Use the `design-approval-gate` procedure to determine whether planning may proceed from the current design inputs.

## Procedure

1. Read the design inputs, evaluation artifacts, milestone index, and all existing policy documents under `docs/policies/`.
2. Determine the design approval status and record whether planning is eligible, conditional, or blocked.
3. Record which policy files were applied and any missing policy coverage that could affect planning quality.
4. Detect shared-file conflicts, ordering requirements, and verification coupling between planned milestones.
5. Break the work into milestones that can be implemented and verified independently.
6. Define the goal, scope, dependencies, target files, the primary coding language, acceptance criteria, and verification plan for each milestone.
7. Record any unsuitable language warning, recommended alternative language, and whether an exception has been explicitly approved.
8. Ensure each milestone is small enough for focused implementation and narrow validation.
9. Update the milestone index and any milestone-specific planning artifacts.
10. Leave completion state changes beyond `Ready` to later workflow stages.

## Required Output Sections

### Milestone Plan

- Goal
- Inputs
- Steps
- Files Expected to Change
- Primary Coding Language
- Acceptance Criteria
- Dependencies
- Verification Plan
- Planning Eligibility

### Planning Notes

- Policy Files Applied
- Missing Policy Coverage
- Design Approval Notes
- Language Suitability Notes
- Conflict Risks
- Sequencing Assumptions
- Open Questions