---
name: milestone-dependency-conflict-detector
description: 'Detect milestone dependencies, shared-file conflicts, sequencing risks, and verification coupling before milestones are marked Ready.'
---

# Milestone Dependency Conflict Detector

## When To Use

- while planning new milestones
- when multiple milestones touch related files or artifacts
- when determining whether milestones may proceed in parallel

## Inputs

- milestone index
- milestone plan documents
- files expected to change per milestone
- dependency assumptions recorded in design or migration artifacts

## Procedure

1. Compare planned milestones for overlapping files, artifacts, or verification scope.
2. Identify ordered dependencies, rollout prerequisites, and sequencing assumptions.
3. Record whether milestones can proceed serially only or may safely run in parallel.
4. Flag conflicts that must be resolved before a milestone moves to `Ready`.

## Required Output Sections

- Milestones Compared
- Shared Files Or Artifacts
- Ordered Dependencies
- Verification Coupling
- Conflict Risk
- Recommended Sequencing