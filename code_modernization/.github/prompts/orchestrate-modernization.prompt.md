---
description: "Coordinate the full Ansible modernization workflow across analysis, evaluation, planning, implementation, verification, and handover."
agent: "modernization-orchestrator"
argument-hint: "Repository scope, objective, and optional milestone target"
---

Coordinate the requested modernization workflow using the stage-specific agents.

Required outcomes:

- determine the current workflow state for the requested scope
- use the workflow state manager before any stage handoff
- invoke the required stages in the correct order
- preserve the verification gate before any milestone is considered complete
- stop and record gaps when authoritative inputs are missing
- end with a clear status summary and handover when appropriate
