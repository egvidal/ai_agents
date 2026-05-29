---
name: workflow-status-reporting
description: 'Report current workflow status and resumability for the Ansible modernization process. Use when identifying active milestone, blocked state, required prerequisites, or next safe stage.'
---

# Workflow Status Reporting

## When To Use

- when resuming a modernization workflow
- when determining the current stage for a milestone or scope
- when deciding whether implementation, verification, or replanning is safe to start
- when checking for stale or conflicting workflow artifacts

## Inputs

- `docs/milestones/status.yaml`
- `docs/milestones/index.md`
- latest relevant verification artifact
- latest relevant handover artifact
- any milestone-specific plan or implementation artifact needed to resolve ambiguity

## Procedure

1. Treat `docs/milestones/status.yaml` as the preferred machine-readable state source.
2. Compare `docs/milestones/status.yaml` against `docs/milestones/index.md` and record any mismatch.
3. Identify the active milestone by the most advanced non-completed state or the explicitly requested scope.
4. Check whether the required upstream artifacts exist for the next stage:
   - analysis output before evaluation
   - evaluation output before planning
   - approved or explicitly accepted design input before planning
   - implementation artifact before verification
   - verification result before completion
5. Inspect the latest verification and handover artifacts to determine blockers, failed verification state, or pending follow-up.
6. Report the next safe stage rather than the broadest possible action.

## Required Output Sections

- Scope Reviewed
- Active Milestone
- Current State
- Latest Verified Artifact
- Blockers Or Missing Inputs
- Next Safe Stage
- State Source Notes