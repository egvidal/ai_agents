# AWX Podman Implementation

## Default Position

- Use Podman as the default packaging and runtime for disposable AWX labs.
- Prefer a single-host, multi-container stack managed by Quadlet or another systemd-aware Podman wrapper.

## Why This Lives Here

- This folder should hold AWX-specific runtime assets, inventories, checks, and teardown logic.
- Orchestration selects this implementation but should not carry AWX-specific deployment steps itself.

## Expected Contents

- `inventory/` for any AWX-local inventory or host references.
- `checks/` for AWX readiness and API health checks.
- `container/` for Containerfiles, compose files, or Quadlets.
- `teardown/` for AWX-local cleanup logic.

## Validation Guidance

- Confirm all AWX containers are healthy.
- Confirm the web UI or API endpoint responds.
- Confirm required backing services are reachable.

## Escalation

- If the goal requires Kubernetes operator parity or scale behavior, route to a k3s-based alternative instead of stretching this implementation.
