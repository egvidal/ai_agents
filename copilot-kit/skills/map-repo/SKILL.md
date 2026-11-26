---
name: map-repo
description: Analyze an existing (brownfield) Ansible repo and write an architecture map under docs/architecture/ - repo structure, what each playbook and role does, execution flow, dependencies, tests and risks. Run only when the user explicitly invokes /map-repo. Reads code, writes only documentation.
argument-hint: "[repo path or name] [--refresh]"
---

# /map-repo - architecture map of an existing repo

Goal: give a human (and later `/spec`) a reliable understanding of what the repo is and does, without re-reading all the code each time.

## Rules

- Read-only on code. The only files you write are under `<repo>/docs/architecture/`. Never commit.
- Evidence over guesses. Every statement about purpose or behavior must come from code or docs you actually read. If you inferred it from names only, label it `inferred`. If you cannot tell, write `unknown` and add it to the open questions. Never invent business purpose.
- Secrets: never print, copy or summarize values of variables that look like secrets (password, secret, token, key, credential), and never open or decrypt vault content. Document variable **names** and purpose only.
- Never overwrite hand-written docs. Only create or refresh files that carry the `generated-by: map-repo` header. If a target path already exists without that header, stop and ask.
- Every artifact is written in English, even if the chat is in another language.
- Checkpoint with the user after the inventory and at the end.

## Procedure

1. **Resolve the target repo.** If it is ambiguous, ask. Do not guess.
2. **Run the inventory** (deterministic, read-only):
   `python3 ~/.copilot/skills/map-repo/scripts/inventory.py <repo path>`
   If the script is not at that path, look for `map-repo/scripts/inventory.py` under `~/.copilot/skills` or the workspace. If PyYAML is missing, tell the user instead of improvising a replacement.
3. **Present the inventory briefly**: number of playbooks and roles, collections, custom plugins, test/CI presence, shell-like task counts, parse errors, vault files. Then **propose the plan**: which playbooks/roles you will document, in what order (entry-point playbooks first, then the roles they use), and in how many batches. If there are more than ~15 roles, ask whether to cover all of them or a subset. Wait for the user's go-ahead.
4. **Detect what already exists.** List `docs/architecture/`. For each generated file, compare its `source-commit` header with the current commit. Skip roles whose doc is current unless `--refresh` was passed or the user asks.
5. **Analyze entry points first.** For each playbook: hosts, plays, role order, required variables, tags, what it ultimately does. Follow `import_playbook`, `include_role`/`import_role`, `include_tasks`/`import_tasks` chains.
6. **Analyze roles in batches of at most 4.** For each role read `tasks/main.yml` and follow its includes, then `defaults`, `meta`, handler and template **names**, and any README. Write the role doc right after each batch so progress survives an interrupted session, and report progress after each batch.
7. **Write the overview and playbooks docs** using the templates in `references/templates.md`. Draw the execution flow and the role-dependency diagram in Mermaid (rules in the same file).
8. **Stop and report**: files written, what is inferred vs verified, notable findings (shell-heavy roles, missing tests, hardcoded values, dead code candidates, unclear ownership), and the open questions that only a human can answer. Suggest the next step (`/spec` for a change, or review of the generated docs).

## Where things go

```
docs/architecture/
  overview.md        # purpose, layout, entry points, flow diagram, deps, tests, findings, open questions
  playbooks.md       # one section per playbook
  roles/<role>.md    # one file per role
```

Each generated file starts with a header comment:
`<!-- generated-by: map-repo | source-commit: <sha> | generated: <YYYY-MM-DD> -->`
and a status line: `Status: generated - pending human review`.

## Quality bar

- A reader who never opened the repo should be able to answer: what does this repo do, how do I run it, what does each playbook/role do, what does it depend on, how is it tested, and what is risky or unclear.
- Prefer short tables and bullet lists over prose. Link to files with repo-relative paths.
- Do not copy code blocks into the docs except a few lines when essential to explain behavior.
