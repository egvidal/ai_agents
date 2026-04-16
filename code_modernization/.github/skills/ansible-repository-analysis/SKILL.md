---
name: ansible-repository-analysis
description: 'Analyze an Ansible repository to understand structure, purpose, functionality, components, and risks. Use for repository intake and discovery before modernization.'
---

# Ansible Repository Analysis

## When To Use

- starting work on a new Ansible repository
- building a repository profile
- identifying inventories, roles, playbooks, plugins, and configuration surfaces
- documenting risks and unknowns before planning

## Inputs

- repository contents
- any existing intake or design documents

## Procedure

1. Inspect the top-level structure and identify the main functional areas.
2. Locate key Ansible assets such as playbooks, roles, inventories, collections, vars, group vars, host vars, plugins, and configuration files.
3. Infer the repository purpose from the available evidence and note any uncertainty.
4. Summarize the current architecture, operational patterns, and risk areas.
5. Write the result into `docs/intake/repository-profile.md` using the required headings.

## Required Output Sections

- Purpose
- Structure
- Functional Areas
- Current Risks
- Open Questions
