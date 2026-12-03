# agy-orchestrator adapter

This adapter serves the Orchestrator (Neon) model through the shared `agy`
CLI. Its [capability map](capabilities.json) selects that one listed ID at
every capability; the model accepts no effort (`--effort` exits 1), so no
`--effort` is passed.
Its [declaration](provides.json) shares `cli: agy` and renders no subagents.

Follow the [agy adapter](../agy/README.md) for entry, setup, launch facts,
usage measurement and undo. Behavior checked with `agy` 1.5.23 on 2026-12-03.
