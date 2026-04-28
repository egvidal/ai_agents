---
name: "Troubleshoot Environment"
description: "Investigate failed provisioning or validation runs and route to the next best corrective action without widening scope."
agent: "Validation Investigator"
argument-hint: "Run id, failed check, or error summary"
---
Troubleshoot the selected environment failure.

Required outputs:
- Identify the failed stage and failure class.
- Point to the exact implementation or input artifact that should change.
- Recommend the next bounded action: fix input, fix implementation, rerun check, or tear down.
- Preserve auditability and resumability.
