# Run State

Store resumable per-run state under `state/runs/<run-id>/`.

- Copy `templates/run/run-state.json` as the base state file.
- Update state at each checkpoint instead of relying on chat history.
