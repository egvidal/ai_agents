---
name: repository-policy-evaluation
description: 'Evaluate a repository against local best-practice and naming-convention documents. Use for gap analysis and prioritization.'
---

# Repository Evaluation

## When To Use

- after repository analysis is complete
- when comparing current state to local policy documents
- when identifying deprecated or inconsistent repository patterns
- when producing a gap analysis for planning

## Inputs

- repository profile or scoped analysis artifact
- relevant policy files under `docs/policies/`

## Procedure

1. Define the evaluation scope and confirm the applicable policy sources.
2. Compare current repository patterns to the required naming, structure, maintainability, and target-state rules.
3. Identify deprecated or risky practices and classify the impact.
4. Organize findings by severity and convert them into actionable recommendations.
5. Write the result to the appropriate evaluation artifact.

## Required Output Sections

- Scope Reviewed
- Policy References
- Findings by Severity
- Recommended Changes
- Deferred Items