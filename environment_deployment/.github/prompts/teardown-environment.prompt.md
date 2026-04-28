---
name: "Teardown Environment"
description: "Safely tear down a disposable environment with explicit scope, evidence preservation, and cleanup reporting."
agent: "Teardown Controller"
argument-hint: "Run id or environment identifier and teardown scope"
---
Tear down the selected environment.

Required outputs:
- Confirm the target scope.
- Run the implementation teardown path.
- Preserve logs, reports, and any requested retained volumes or artifacts.
- Update teardown evidence and final run state.
