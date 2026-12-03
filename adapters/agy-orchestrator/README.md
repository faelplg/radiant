# agy-orchestrator adapter

This adapter serves Orchestrator (Neon) models through the shared `agy` CLI.
Its [capability map](capabilities.json) selects one full listed model ID per
Radiant capability; each ID fixes its effort, so no `--effort` is passed.
Its [declaration](provides.json) shares `cli: agy` and renders no subagents.

Follow the [agy adapter](../agy/README.md) for entry, setup, launch facts,
usage measurement and undo. Behavior checked with `agy` 1.5.23 on 2026-12-03.
