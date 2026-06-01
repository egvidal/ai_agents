---
name: validation-cookbook
description: 'Choose and document narrow, sufficient validation checks for implementation and verification. Use when selecting lint, build, syntax, targeted test, framework-specific, or policy-conformance evidence.'
---

# Validation Cookbook

## When To Use

- after implementing a milestone and before formal verification
- during verification when selecting the narrowest sufficient checks
- when evidence quality must be explained in implementation or verification artifacts

## Validation Patterns

### Lint Or Static Analysis

- Use when source files, scripts, configuration, or other lint-covered assets changed.
- This proves the changed slice passes repository linting or static-analysis rules for style and common defect patterns.
- Capture the command, scope, pass or fail result, and any rule exceptions.
- This is insufficient by itself when runtime behavior, build output, configuration resolution, or integration behavior changed.

### Build, Typecheck, Or Syntax Validation

- Use when an entrypoint, schema, template, generated artifact, or typed source surface changed.
- This proves the changed slice is syntactically or structurally valid for the target toolchain.
- Capture the command, validated path, inputs or environment assumptions if required, and result.
- This is insufficient by itself when behavior-specific logic or external integration changed.

### Framework-Specific Configuration Or Integration Validation

- Use when configuration resolution, dependency wiring, deployment descriptors, or framework-specific behavior changed.
- This proves the configuration or integration structure required for the milestone still resolves correctly.
- Capture the scope checked, command used, and any environment assumptions.
- This is insufficient by itself when the change alters core application logic or user-facing behavior.

### Targeted Tests

- Use when the milestone changes a bounded path that has a runnable targeted test or behavior check.
- This proves the changed behavior works correctly in the specific area affected.
- Capture the exact target exercised, command, expected result, and observed result.
- This is insufficient by itself when static conformance or syntax quality also matter.

### Policy Conformance Review

- Use when the milestone is primarily structural, documentary, or naming-oriented, or when executable checks are unavailable for the slice.
- This proves the changed slice was reviewed against local policy documents and any approved exceptions.
- Capture the policy files applied, the conformance finding, and why executable checks were limited or unnecessary.
- This is insufficient by itself when executable validation exists and can materially reduce uncertainty.

## Selection Procedure

1. Start from the exact files and behavior changed by the milestone.
2. Choose the narrowest validation pattern or combination that proves the required state.
3. Prefer executable checks over inspection when an executable check exists for the changed slice.
4. If executable checks are unavailable, record the limitation and use policy-conformance review plus artifact evidence.
5. When domain-specific checks exist, include them explicitly as part of the selected validation set.
6. Explain why the selected checks are sufficient and what residual risk remains, if any.

## Required Output Sections

- Changed Slice
- Checks Selected
- Why These Checks Are Sufficient
- Evidence Captured
- Known Validation Limits