---
name: tasks
description: Break an approved spec into small, vertical, verifiable tasks (tasks.md), each linked to acceptance criteria. Run only when the user explicitly invokes /tasks. Writes no code.
argument-hint: "<spec folder or number, e.g. 003>"
---

# /tasks - approved spec to task list

Goal: produce `specs/<NNN>-<slug>/tasks.md` that a human approves before implementation.

## Rules

- Do not invent requirements. Everything must trace back to an acceptance criterion in the spec.
- Do not write code in this phase.
- Every artifact is written in English, even if the chat is in another language.
- Stop at the end and wait for the user's approval.

## Procedure

1. **Resolve the spec.** Use the argument; if missing or ambiguous, list the specs under `specs/` and ask.
2. **Gate on approval.** If `Status` in `spec.md` is not `approved`, stop and say so. Do not plan from a draft.
3. **Re-read the code the spec touches** to ground the tasks. Mark anything you could not verify as an assumption and surface it to the user instead of building on it.
4. **Slice vertically and small.** Each task must leave the repo in a working, lintable state, and be doable in one sitting. Prefer one concern per task. If the list grows beyond ~12 tasks, propose splitting the spec instead.
5. **Documentation task.** If the spec changes behavior, variables, procedures or workflows that existing documentation describes (READMEs, `docs/`), add a final task titled `Documentation` that covers the affected acceptance criteria and lists which docs you verified are affected, by reading them. It is executed with `/document`. Do not add it if no existing documentation is affected; if you cannot tell, ask.
6. **Write `tasks.md`** with the template below.
7. **Stop.** Summarize, list assumptions/questions, and tell the user to review. The next command is `/implement`.

## tasks.md template

```markdown
# Tasks - <NNN> <Title>

- Spec: ./spec.md
- Status: draft            <!-- draft | approved -->

## T1 <short title>
- [ ] Done
- Covers: AC-1, AC-2
- Plan:
  - <step, max 5 bullets>
- Likely files: <paths> (unverified guesses are marked "unverified")
- Verification:
  - lint: <ansible-lint / syntax-check target>
  - local: <exact command, or "n/a">
  - manual: <what a human must confirm on a real host, or "n/a">

## Pending manual verification
Criteria that can only be confirmed on a real host, with what to check.
```

## Checks before stopping

- Every AC appears in at least one task's `Covers`.
- Every task states how it is verified; if a task has no way to be verified here, say so explicitly.
- Dependencies between tasks are visible from the order (state them if not obvious).
