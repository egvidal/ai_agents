---
name: infrastructure-delivery-runbook
description: 'Plan, deploy, and validate infrastructure delivery requests such as virtual hosts, clustered services, app stacks, or containerized platforms like AWX on Podman.'
---

# Infrastructure Delivery Runbook

## When To Use

- when deploying a virtual host or base environment
- when setting up clustered infrastructure such as Pacemaker
- when deploying an application platform such as AWX on Podman
- when converting a natural-language infrastructure request into an executable delivery plan

## Inputs

- target infrastructure request
- repository-local automation assets if present
- environment details such as OS, container runtime, network assumptions, storage requirements, and target hosts
- validation expectations for the requested platform

## Procedure

1. Capture the requested end state and identify missing critical facts.
2. Inspect the repository for reusable automation content before creating new delivery logic.
3. Choose the narrowest safe delivery path:
   - existing automation assets or deployment modules
   - container tooling such as Podman
   - operating system provisioning commands
   - service-specific configuration steps
4. Break delivery into phases:
   - prerequisite checks
   - configuration or installation
   - service startup or provisioning
   - validation
5. Record assumptions, commands, changed files, and any manual follow-up.
6. Validate with the narrowest checks that prove the service or infrastructure is usable.

## Required Output Sections

- Request Scope
- Required Inputs
- Delivery Path Chosen
- Execution Steps
- Validation Plan
- Follow-up Notes