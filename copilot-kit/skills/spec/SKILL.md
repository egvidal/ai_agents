---
name: spec
description: Turn a requirement into a written spec (context, goals, non-goals, acceptance criteria with a verification method each, open questions) for an Ansible/automation repo. Run only when the user explicitly invokes /spec. Writes no code and no tasks.
argument-hint: "<requirement in a sentence or two>"
---

# /spec - requirement to spec

Goal: produce `specs/<NNN>-<slug>/spec.md` that a human approves before anything is planned or built.

## Rules

- Do not invent. Missing information is asked, never filled in.
- Do not write tasks, plans or code in this phase.
- Every artifact you create is written in English (titles, IDs, text), even if the chat is in another language.
- Stop at the end and wait for the user's approval.

## Procedure

1. **Resolve the target repo.** If the workspace has more than one repo or the target is not unambiguous, ask which one. Do not guess.
2. **Check `specs/` is excluded from git.** Look for `specs/` in `<repo>/.git/info/exclude`. If it is missing, tell the user and ask before adding it. Never edit `.gitignore`.
3. **Read context, only what the requirement needs:**
   - Repo policies and conventions (`.github/copilot-instructions.md`, anything under `docs/` that states standards).
   - The architecture map under `docs/architecture/` (produced by `/map-repo`), if one exists: read `overview.md` first, then only the role docs the requirement touches. If none exists and the requirement touches code you do not understand, suggest running `/map-repo` and ask the user before continuing.
   - The existing code the requirement touches (roles, playbooks, vars, inventories, collections).
   - Existing specs under `specs/` that overlap.
4. **Ask clarifying questions first** (batch them, keep them few and concrete). Wait for the answers before writing the spec. If the requirement is already unambiguous, say so and continue.
5. **Create the folder** `specs/<NNN>-<slug>/` (next free number, kebab-case slug) and write `spec.md` with the template below.
6. **Stop.** Summarize in a few lines, list the open questions, and tell the user to review and set `Status: approved` (or ask you to). The next command is `/tasks`.

## spec.md template

```markdown
# <NNN> - <Title>

- Status: draft            <!-- draft | approved -->
- Repo: <repo name>
- Created: <YYYY-MM-DD>

## Context
Why this is needed. Facts only, from the requirement and from code/docs you actually read.

## Goal
One short paragraph: the behavior that must exist when this is done.

## Non-goals
What is explicitly out of scope.

## Constraints and policies
Policies, conventions or compatibility constraints that apply (cite the file where each comes from).

## Observed impact
Files/roles/playbooks you verified are affected. Mark anything not verified as "unverified".

## Acceptance criteria
### AC-1 <short name>
- Given <state>
- When <action>
- Then <observable outcome>
- Verification: lint | local | manual

(2-3 criteria per concern. If more than ~8 criteria are needed, propose splitting the spec.)

## Open questions
Anything unresolved. Empty only if truly nothing is open.
```

## Verification tags

- `lint`: provable with `ansible-lint` and `ansible-playbook --syntax-check`.
- `local`: provable in the current environment (e.g. check mode against localhost, pytest for custom modules/filters). Only use it if you can name the concrete command that would run here. If unsure, ask.
- `manual`: needs a real target host (e.g. a specific OS version). It stays pending until the user confirms it by hand.

Never tag a criterion `local` or `lint` to make it look verifiable. Be honest about what can only be checked manually.
