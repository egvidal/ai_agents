---
name: milestone-review
description: 'Review a milestone for behavioral risk, policy conformance, scope drift, and missing evidence. Use for structured pre-verification or post-implementation review.'
---

# Milestone Review

## When To Use

- before verification to spot obvious issues
- after implementation to review risk and scope alignment
- when a milestone needs a structured quality review

## Inputs

- milestone definition
- implementation log
- relevant policy files under `docs/policies/`
- changed repository files

## Procedure

1. Review the milestone scope and intended target state.
2. Compare the implemented changes to the milestone scope and acceptance criteria.
3. Check conformance against all relevant existing policy files.
4. Identify regressions, risks, scope drift, and missing evidence.
5. Record findings clearly so implementation or verification can act on them.

## Required Output Sections

- Scope Reviewed
- Policy References
- Findings
- Risks
- Missing Evidence
- Recommended Action
