---
name: implement
description: Implement exactly one task from an approved tasks.md with the smallest change, run its verification (ansible-lint, syntax-check, local checks), then stop. Run only when the user explicitly invokes /implement.
argument-hint: "<task id, e.g. T3> (default: next unchecked task)"
---

# /implement - one task at a time

Goal: complete one task, verify it, report honestly, and stop.

## Hard rules

- One task per run. Never start the next one.
- Smallest change that satisfies the task. No refactors, abstractions, renames or cleanups that were not asked for.
- Never commit, push or stage.
- Never edit `spec.md`. Only update the checkbox/notes of the current task in `tasks.md`.
- Never weaken verification to make it pass: no `# noqa`, no `skip_list`/`warn_list` changes, no edits to `.ansible-lint`, no deleting or loosening checks. If a rule seems wrong for the case, stop and ask.
- Never touch files outside the task's scope. If the task needs them, stop and ask.
- Do not edit the AI kit itself (skills, agents, hooks) unless the user explicitly asks.
- Every artifact (code comments, variable names, docs, commit-style text) is written in English.

## Procedure

1. **Resolve context.** Identify the target repo (ask if ambiguous), the spec folder, and the task (argument, or the first unchecked task).
2. **Gate.** `spec.md` and `tasks.md` must both be `approved`. If not, stop and say so.
3. **Restate** the task, its acceptance criteria and its planned verification in a few lines.
4. **Implement** the minimal change. Follow the repo's conventions and policies; read neighboring code first.
   - If the task is a documentation task, do not write the docs yourself: invoke the `document` skill, passing the scope, the authoritative inputs (what the earlier tasks changed and their verification results, copied as reported) and the audience. Documentation tasks never touch code, and the skill's output summary goes in your report.
5. **Verify**, in this order, using the verification listed in the task:
   - `ansible-lint` on the changed files, using the repo's existing configuration (do not create or alter one).
   - `ansible-playbook --syntax-check` on the relevant playbook. For a role with no playbook entry point, say that the syntax check could not be run and why; do not invent a playbook.
   - Any `local` check named in the task.
6. **If verification fails**, follow the failure policy below.
7. **If it passes**, tick the task in `tasks.md` only for what was actually verified. Criteria tagged `manual` stay under "Pending manual verification"; never mark them as verified.
8. **Report and stop**: files changed, what ran and the results, what remains manual, and the suggested next command (`/implement` for the next task, or `/next`).

## Failure policy

Fix and re-run on your own only when the failure is mechanical and inside the task's scope (lint violation, syntax error, typo). Maximum 2 fix attempts.

Stop and report (no more edits) when any of these is true:
- The same failure repeats after a fix.
- The failure suggests the spec or the task is ambiguous or wrong.
- The fix would require touching files outside the task.
- The failing check is `manual`, or cannot be run in this environment.

When stopping, report: what failed (with the relevant output), your hypothesis, and 2-3 options for the user to choose from.

## Notes

A PostToolUse hook may already run ansible-lint after your edits. That does not replace step 5: run the verification yourself and report its result.
