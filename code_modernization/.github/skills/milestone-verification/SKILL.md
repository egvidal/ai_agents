---
name: milestone-verification
description: 'Verify a milestone using acceptance criteria, execution evidence, and repo-appropriate checks. Use to decide pass or fail and gate completion.'
---

# Milestone Verification

## When To Use

- after milestone implementation
- when deciding whether a milestone has reached the required state
- when producing evidence for completion or failure routing

## Inputs

- milestone definition
- implementation log
- governing primary-language decision artifacts
- `docs/verification/acceptance-criteria.md`

Use the `validation-cookbook` procedure when choosing which checks are sufficient.

## Procedure

1. Read the milestone scope, acceptance criteria, implementation evidence, and the approved primary-language decision.
2. Confirm that created or modified code stays within the primary coding language decision or an approved exception.
3. Choose the narrowest checks that can validate the required state.
4. Record why those checks are sufficient for the changed slice.
5. Run and record the checks, including failures and supporting evidence.
6. Decide the result based on the defined acceptance criteria.
7. Update the verification report and milestone index.

## Pass And Fail Rules

- pass only when the required state is demonstrated by evidence
- fail when checks do not pass or evidence is insufficient
- route failures to implementation for local defects
- route failures to planning or evaluation for target-state defects

## Required Output Sections

- Milestone ID
- Checks Performed
- Evidence
- Language Compliance Review
- Sufficiency Rationale
- Result
- Defects
- Required Follow-up
