---
name: ansible-validation-cookbook
description: 'Choose and document narrow, sufficient Ansible validation checks for implementation and verification. Use when selecting lint, syntax, inventory, targeted test, or policy-conformance evidence.'
---

# Ansible Validation Cookbook

## When To Use

- after implementing a milestone and before formal verification
- during verification when selecting the narrowest sufficient checks
- when evidence quality must be explained in implementation or verification artifacts

## Validation Patterns

### Ansible Lint

- Use when task files, roles, playbooks, or other lint-covered automation code changed.
- This proves the changed slice passes repository linting rules for style and common defect patterns.
- Capture the command, scope, pass or fail result, and any rule exceptions.
- This is insufficient by itself when runtime behavior, inventory resolution, or syntax-sensitive templating changed.

### Syntax Validation

- Use when a playbook, role entrypoint, include, or templated task structure changed.
- This proves the changed slice is syntactically valid for Ansible parsing.
- Capture the command, validated path, inventory or extra variables used if required, and result.
- This is insufficient by itself when inventory data, role wiring, or behavior-specific logic changed.

### Inventory Validation

- Use when inventories, group vars, host vars, or inventory-dependent playbooks changed.
- This proves the inventory structure required for the milestone still resolves correctly.
- Capture the scope checked, command used, and any environment assumptions.
- This is insufficient by itself when the change alters role logic or playbook execution behavior.

### Targeted Tests

- Use when the milestone changes a bounded automation path that has a runnable targeted test or behavior check.
- This proves the changed workflow behaves correctly in the specific area affected.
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
5. Explain why the selected checks are sufficient and what residual risk remains, if any.

## Required Output Sections

- Changed Slice
- Checks Selected
- Why These Checks Are Sufficient
- Evidence Captured
- Known Validation Limits