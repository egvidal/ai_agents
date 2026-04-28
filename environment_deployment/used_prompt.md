Create a complete VS Code/Copilot-style agent orchestration for environment deployment and test-lab provisioning.

Scope:
- The goal is to design agents, prompts, skills, and supporting docs for building disposable or repeatable test environments.
- Target environments may include:
  - AWX instances
  - Pacemaker clusters
  - Node.js servers
  - MongoDB servers
  - supporting infrastructure needed for integration or validation
- Prefer Podman over heavier virtualization/container approaches whenever Podman is a reasonable fit.
- If Podman is not appropriate for a component, document why and propose the next-best approach.

What I want you to produce:
- a recommended repository/workspace structure
- a root instruction model for this environment-deployment workspace
- the set of custom agents needed
- the set of prompts needed
- the set of skills needed
- the supporting docs/artifacts the workflow should maintain
- the workflow/lifecycle for planning, provisioning, validating, troubleshooting, and tearing down environments
- clear boundaries between orchestration logic and environment-specific implementation logic

Design constraints:
- optimize for repeatability, safety, auditability, and resumability
- assume environments may be partially containerized, partially host-based, or mixed
- prefer bounded, specialized leaf agents with a parent orchestrator when useful
- define what should be an always-on instruction vs an agent vs a prompt vs a skill
- include validation guidance for each environment type where possible
- include failure-routing guidance for provisioning failures vs design/input problems
- include handover/logging guidance, but do not create fake runtime logs
- explicitly call out where secrets, credentials, inventories, topology definitions, and health checks should live
- make Podman the default packaging/runtime option for AWX and any services where it is suitable
- for Pacemaker, explain whether Podman is suitable, partially suitable, or unsuitable, and what alternative deployment model should be used

Please deliver the result in this order:
1. Recommended high-level architecture
2. Proposed folder structure
3. Proposed AGENTS/instruction strategy
4. Proposed custom agents with responsibilities, tools, and boundaries
5. Proposed prompts with example trigger wording
6. Proposed skills with responsibilities and expected inputs/outputs
7. Proposed docs/artifacts and what each one is for
8. Recommended workflow stages and state transitions
9. Podman-first deployment strategy by environment type
10. Risks, tradeoffs, and open design questions

Be concrete and opinionated.
Do not stay generic.
When there are multiple valid options, recommend one default and explain why.
The user will just provide a prompt asking for a specific asset deployment (for instance: "build an AWX instance ready for testing Ansible playbooks which live locally on this laptop"). The agent working on that query will have to populate each required documents with the provided details and ask the user for further clarifications, if required.
