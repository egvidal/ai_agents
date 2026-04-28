---
name: "Validate Environment"
description: "Run environment readiness checks, collect evidence, and classify failures for AWX, Pacemaker, Node.js, MongoDB, or mixed labs."
agent: "Validation Investigator"
argument-hint: "Run id or environment identifier"
---
Validate the selected environment.

Required outputs:
- Run implementation-local health checks.
- Record evidence under `artifacts/runs/<run-id>/validation/`.
- Update the validation report and readiness state.
- Classify any failure as input/design, dependency/platform, provisioning execution, or validation defect.
