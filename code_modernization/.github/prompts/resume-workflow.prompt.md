---
description: "Resume the Ansible modernization workflow from the current safe stage using repository artifacts."
agent: "workflow-state-manager"
argument-hint: "Repository scope and optional milestone"
---

Determine the current workflow state and the next safe stage for resuming work.

Required outcomes:

- identify the active milestone or relevant scope
- report the current state and blockers
- state the next safe stage and prerequisite gaps