# ADR-0005: adapters sharing a harness CLI

- Date: 2026-12-03
- State: `accepted` owner decisions on 2026-12-03; Build awaiting acceptance
- Owner: Fael
- Originating Radiant revision: `51304981b39c79830995a6d9c283ebaf54a80b1f`
- Implementation: [TC-0007](../plans/TC-0007-agy-adapter.md), issue [#29](https://github.com/faelplg/radiant/issues/29)
- Extends: [ADR-0004](ADR-0004-routing-policy-and-resolution.md), adapter identity and the agy question

## Intent

Serve the owner's docs, large refactor, large read and critique routes using
agy without changing the routing schemas, validators, resolver or renderer.

## Context and constraints

The [probe record](../plans/TC-0007-agy-adapter.md#3-inputs) found several
model families behind one CLI. Reads need Gemini, large refactors need the
Orchestrator, and critique of a Codex Build needs Claude through agy. One
model per capability for a single agy adapter cannot serve all these routes.

Each listed Gemini and Claude ID fixes its effort; the Orchestrator ID
names none and refuses any effort. A conflicting `--effort` fails for a
Gemini or Claude ID. Family IDs can hide a default selection.
Consumers require the existing three-tier string map. File-defined subagents
with a per-agent model have no verified installation path.

## Options considered

1. Three sibling adapters with one shared CLI. Chosen: each remains a
   three-capability map, and existing discovery and resolution work unchanged.
2. Named model variants in one adapter. Rejected: new keys and consumer
   protocol changes would be needed; older readers could choose another model.
3. One adapter now, other routes later. Rejected: leaves large refactors and
   Claude critique unserved, which are central to issue #29.

## Decisions

The owner selected all six option A answers and confirmed the acceptance
reading and subagent scope in
[TC-0007 section 18](../plans/TC-0007-agy-adapter.md#18-owner-decisions).

An adapter represents one model family on one harness CLI. Several adapters
may share `cli`; a routing `harness` selects an adapter, not a CLI. Each
adapter still maps exactly `deep`, `standard` and `light` and declares its
own `efforts`. `agy`, `agy-claude` and `agy-orchestrator` share `cli: agy`.
The Orchestrator maps every tier to one ID.

Full listed IDs live only in each `capabilities.json`. IDs that fix effort
go with `efforts: []`: resolved effort is `None` and no `--effort` is passed.
Schema 2 refuses explicit efforts; schema 1 preserves validation compatibility
and resolution omits unsupported efforts with a reason.

All three declare `provides: []` and `subagents: null`. Browser support waits
for an effect probe; rendering waits for a separate subagent follow-up.
Launch flags remain operator/backend mechanics, including `--mode plan` for
read-only roles. They do not become new fact keys.

## Consequences

The owner routes validate through data additions alone. The schema 2 example
moves critique to agy-claude and adds docs-only, large-refactor and
second-opinion; the schema 1 fixture and its golden table remain historical
evidence. Tests read model IDs from adapters rather than duplicating them.

Every adapter adds navigation entries and its own README. Another effort at
the same capability requires another adapter under this shape. Backends
should use `cli` for launch kind and flag branches; discovery alone does not
prove backend support. Demerzel launch adoption remains its own change in
[Demerzel #60](https://github.com/faelplg/demerzel/issues/60).

Offline gates, before/after tests, mutation proofs and byte comparisons are
recorded in TC-0007 section 16. The orchestrator must add real agy checks and
independent critique before acceptance; this record does not assert they ran.

## Out of scope

- Multiple models in one capability value or new schema keys.
- Validator, resolver, renderer, existing adapter or frozen fixture changes.
- Vendor enforcement, user routing migration and consumer edits.
- agy subagent templates, rendering and browser capability claims.

## Amendments

- **2026-12-03:** [TC-0008](../plans/TC-0008-agy-subagents.md#16-completion-report)
  probed the subagent follow-up. agy loads file-defined agents, but their
  `model` takes only a tier or `inherit` and refuses full model IDs. The
  three adapters therefore keep `subagents: null`; issue
  [#82](https://github.com/faelplg/radiant/issues/82) closes with this evidence.
