# MongoDB Podman Implementation

## Default Position

- Use Podman by default for standalone or small replica-set labs.
- Move to VM-backed nodes only when storage or kernel semantics are part of the test objective.

## Expected Contents

- `container/` for runtime assets.
- `checks/` for readiness, authentication, and replica-set state.
- `teardown/` for volume-aware cleanup.

## Validation Guidance

- Confirm the server or replica set reaches the expected state.
- Confirm authentication and primary election behavior if relevant.
- Confirm named volumes or bound storage are attached correctly.
