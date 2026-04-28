# Node.js Podman Implementation

## Default Position

- Use Podman by default.
- Prefer rootless containers unless the application needs privileged networking or host integration.

## Expected Contents

- `container/` for Containerfiles and runtime definitions.
- `checks/` for HTTP readiness, dependency connectivity, and smoke tests.
- `teardown/` for container and volume cleanup.

## Validation Guidance

- Confirm the service starts.
- Confirm its health endpoint or primary route responds.
- Confirm upstream dependencies resolve.
