---
description: "Verify a named modernization milestone using acceptance criteria, required checks, and completion gating rules."
agent: "milestone-verifier"
argument-hint: "Milestone ID"
---

Verify the named milestone.

Required outcomes:

- run the required milestone checks
- record evidence and outcome in a verification report
- set milestone status to `Completed` only on pass
- set milestone status to `Failed Verification` on failure and record follow-up
