---
name: repository-intake-analysis
description: 'Analyze a repository to understand structure, purpose, functionality, components, and risks. Use for repository intake and discovery before planning.'
---

# Repository Analysis

## When To Use

- starting work on a new repository
- building a repository profile
- identifying major code, configuration, documentation, automation, or deployment surfaces
- documenting risks and unknowns before planning

## Inputs

- repository contents
- any existing intake or design documents

## Procedure

1. Inspect the top-level structure and identify the main functional areas.
2. Locate key repository assets such as source modules, entrypoints, configuration files, scripts, documentation, deployment assets, integrations, or framework-specific resources.
3. Infer the repository purpose from the available evidence and note any uncertainty.
4. Summarize the current architecture, operational patterns, and risk areas.
5. Write the result into `docs/intake/repository-profile.md` using the required headings.

## Required Output Sections

- Purpose
- Structure
- Functional Areas
- Current Risks
- Open Questions