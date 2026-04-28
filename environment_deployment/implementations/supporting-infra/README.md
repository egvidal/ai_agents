# Supporting Infrastructure Implementations

## Default Position

- Prefer Podman for auxiliary services such as reverse proxies, DNS stubs, test harnesses, and utility APIs.
- Move to host-based services only when privileged networking, kernel modules, or routing semantics are the thing under test.

## Expected Contents

- `container/` for service packaging.
- `checks/` for connectivity and readiness.
- `teardown/` for cleanup logic.
