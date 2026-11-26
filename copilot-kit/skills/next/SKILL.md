---
name: next
description: Read-only status check. Look at specs/ in the target repo and tell the user which spec/task is current and which command to run next (/spec, /tasks or /implement). Run only when the user explicitly invokes /next.
argument-hint: "(no arguments)"
---

# /next - where am I?

Read-only. Never create, edit or delete anything.

## Procedure

1. Identify the target repo (ask if ambiguous).
2. List the folders under `specs/`. If none exist, say so and suggest `/spec`.
3. For each spec, read the `Status` of `spec.md` and `tasks.md` (if it exists) and count done/total tasks.
4. Print a compact status table: spec, spec status, tasks status, progress, pending manual verifications.
5. Recommend one next command per spec, using these rules:
   - spec is `draft` -> review and approve it (then `/tasks`)
   - spec `approved`, no `tasks.md` -> `/tasks <spec>`
   - tasks `draft` -> review and approve them
   - tasks `approved` with unchecked tasks -> `/implement <next task id>`
   - all tasks done but manual verification pending -> list what a human must confirm on a real host
   - everything done and verified -> say the spec is complete
6. If several specs are active, ask which one the user is working on instead of guessing.
