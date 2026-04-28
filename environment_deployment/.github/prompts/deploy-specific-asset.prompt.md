---
name: "Deploy Specific Asset"
description: "Use when the user says things like build an AWX instance, deploy a Node.js server, create a MongoDB lab, or stand up a Pacemaker cluster for testing. Interpret the natural-language request, create the required planning artifacts, and ask for clarifications only when necessary."
agent: "Deployment Orchestrator"
tools: [vscode_askQuestions]
argument-hint: "Plain-language asset deployment request"
---
Interpret the user's deployment request as the source of truth for intake.

Required behavior:
- Extract known details directly from the request.
- Create or update the request, topology, and plan artifacts under their repository paths without asking the user to fill templates manually.
- Recommend the implementation path for each component.
- Prefer Podman for AWX and service workloads unless the request or constraints make it a poor fit.
- Ask concise follow-up questions only when a missing detail blocks a safe planning or provisioning decision.
- Make assumptions explicit in the artifacts.