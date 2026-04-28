---
description: "Use when editing implementation contracts, inventories, checks, or deployment logic under implementations/. Enforces the boundary between orchestration and environment-specific behavior."
applyTo: "implementations/**"
---
# Implementation Contract Rules

- Keep implementation folders self-describing: every implementation must declare prerequisites, inputs, outputs, validation commands, and teardown commands.
- Do not encode orchestration policy here. Implementation folders define how a specific environment type is built and checked, not when to do it.
- Keep health checks close to the thing they validate.
- Keep inventories, group variables, and host data local to the implementation.
- Secret values must not be committed. Only commit templates, schemas, or pointer files.
- If Podman is unsuitable for the implementation, say why explicitly and document the preferred host-based or VM-based model.
