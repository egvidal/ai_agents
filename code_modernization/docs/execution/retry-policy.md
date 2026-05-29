# Retry Policy

Use this document to keep implementation and verification retry behavior consistent.

## Implementation Retry

- Default limit: 2 attempts for the same local defect pattern before manual review
- Allowed when: the milestone plan and target state remain valid
- Required recording: each retry attempt must be recorded in the implementation log and changelog

## Verification Retry

- Default limit: 1 rerun after a local implementation fix for the same failure class
- Allowed when: the failure was classified as a local implementation defect or a transient environment issue that was repaired
- Required recording: verification report must reference the prior failed attempt

## Manual Review Trigger

Escalate for manual review when:

- the same failure repeats after the allowed retries
- the routing classification changes between attempts
- the target design or acceptance criteria appear unstable

## Handover Requirement

When retries remain pending or are exhausted, the handover must record the retry status and the next required action.
