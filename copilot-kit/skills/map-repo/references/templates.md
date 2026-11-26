# Templates and rules for /map-repo output

## Mermaid rules

- Use fenced blocks with the `mermaid` language tag.
- Prefer `flowchart TD` (or `LR` for short chains). One diagram, one idea.
- Keep each diagram under ~15 nodes; split it otherwise.
- Node ids are simple (`A`, `pb_patch`, `role_common`); put the readable text in quoted labels: `A["Patch playbook"]`.
- Do not put secrets, hostnames or variable values in labels.
- Show only what you verified; draw inferred links with a dashed edge (`-.->`) and say so in the text.

## overview.md

```markdown
<!-- generated-by: map-repo | source-commit: <sha> | generated: <YYYY-MM-DD> -->
# <Repo name> - architecture overview

Status: generated - pending human review

## Purpose
What the repo does, in 2-4 sentences. Cite the source (README, meta, playbook names). Mark `inferred` if needed.

## Repository layout
Table: path | what lives there | notes.

## Entry points
Table: playbook | purpose | target hosts | roles used.

## Execution flow
Mermaid flowchart of the main path(s) from entry playbook to roles.

## Roles
Table: role | purpose (one line) | used by | depends on | doc link.

## Role dependencies
Mermaid diagram (only if there are dependencies worth showing).

## Variables and inventory conventions
Where variables are defined (defaults, group_vars, vars_files), naming conventions observed, inventory layout. Names only, never secret values.

## External dependencies
Collections, roles, system tools, Python packages, with versions where pinned.

## Testing and quality
ansible-lint/yamllint configuration, molecule, pytest, CI pipelines: what exists, what does not.

## Findings
Observed facts that matter for future changes: shell/command-heavy tasks, missing tests, duplicated logic, hardcoded values, unreferenced roles/files, version or OS assumptions. Each with a file reference.

## Open questions
Things only a human can answer.
```

## playbooks.md

```markdown
<!-- generated-by: map-repo | source-commit: <sha> | generated: <YYYY-MM-DD> -->
# Playbooks

Status: generated - pending human review

## <playbooks/name.yml>
- Purpose: <verified or inferred>
- Target hosts: <pattern>
- Plays: <count> (list names)
- Role order: <role1 -> role2 -> ...>
- Required variables: <names>
- Tags: <tags>
- Imports/includes: <other playbooks>
- Notes: <privilege escalation, serial, delegation, anything unusual>
```

## roles/<role>.md

```markdown
<!-- generated-by: map-repo | source-commit: <sha> | generated: <YYYY-MM-DD> -->
# Role: <role name>

Status: generated - pending human review

- Path: <path>
- Purpose: <verified or inferred>
- Used by: <playbooks / roles>
- Depends on: <meta dependencies, include_role targets>
- Platforms/conditions: <OS families or versions the role handles, from `when` conditions and meta>

## Inputs
Table: variable | where defined | meaning (if evident). Names only.

## What it does
Ordered stages of the main task flow, each with the file that implements it.

## Handlers, templates and files
Names and purpose.

## Tests
Molecule/pytest/other, or "none found".

## Notes and risks
Shell/command tasks, idempotency concerns, hardcoded values, anything surprising. Each with a file reference.

## Unknowns
What could not be determined from the code.
```
