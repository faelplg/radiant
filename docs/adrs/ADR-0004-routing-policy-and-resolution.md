# ADR-0004: routing policy and resolution with adapter-owned harness facts

- Date: 2026-12-03
- State: `accepted` design decisions on 2026-12-01; Build awaiting acceptance
- Owner: Fael
- Originating Radiant revision: `ee7f40d044e1910e3b90a249ced25695be96b4a1`
- Implementation: [TC-0005](../plans/TC-0005-single-source-harness-facts.md), units .1 to .3
- Extended by: [ADR-0005](ADR-0005-adapters-sharing-a-harness-cli.md), adapters sharing a harness CLI
- Extended by: [ADR-0008](ADR-0008-vendor-independent-verification.md), vendor-independent verification
- Partly supersedes: [ADR-0002](ADR-0002-backend-dispatch-demerzel.md), "Routing rules format"

The owner chose all seven options recorded in TC-0005 section 18 and
subsequently authorized the Build. This ADR records those decisions;
implementation acceptance remains separate. ADR-0002 holds outside the routing
format replaced here, and [ADR-0003](ADR-0003-demerzel-independent-core.md)
continues to define the consumer boundary.

## Intent

A harness fact should change in one adapter file. Unit-type policy should
express constraints independently of the machine's harness selection, without
changing the resolution of the existing rules.

## Context and constraints

The renderer held a second adapter table; discovery differed between gates;
Demerzel held CLI and accepted-effort tables. Rules mixed unit policy with
machine resolution, while docs copied model IDs from adapter maps.

Consumers read pinned files and validator output. Their model maps and
`provides` list must keep their shape. Schema 1 files keep their validation
and output protocol, and rendered subagents and the global block stay
byte-identical. No vendor rule, new harness or public resolve command is
introduced.

## Decisions

| Decision | Choice |
| --- | --- |
| Adapter identity and reading | One discovery/fact module; a directory needs README, capabilities and provides files |
| Model facts | `capabilities.json` remains the unchanged three-tier string map |
| CLI, efforts, subagent rendering | Required `cli`, `efforts`, `subagents` fields in the existing `provides.json`, preserving `provides` |
| Routing schema 2 | `policy` carries rules, constraints and default profile; named `resolution` profiles carry ordered candidates |
| Capabilities | Rule constraints are inherited only by candidates without an explicit capability; explicit capability cannot be below a referencing rule's constraint |
| Validator output | Fold schema 2 to the existing rules/use/default shape, retaining the schema 2 marker and optional metadata |
| Effort compatibility | Schema 1 accepts non-empty requests and omits unsupported levels with a reason; schema 2 refuses unlisted levels before resolution |
| Reference resolution | Library function over the folded view; no new command |
| Schema 1 lifetime | No end date; removal requires a later owner decision and separate issue after consumer and dotfiles migration |
| Documentation | Point to adapter models and efforts instead of copying current facts |

Named profiles are necessary because two rules at the same capability can
select different harnesses or efforts. A capability-keyed resolution map
cannot reproduce the golden table. A third harness-facts file would split
facts outside the two files issue #35 names, so the existing declaration is
extended instead.

## Boundaries

Radiant owns formats, discovery, facts, validation, folding and reference
resolution. Demerzel owns backend support, flags, hooks, launch and approval
mechanics. Its existing readers can consume the folded view before
[Demerzel #60](https://github.com/faelplg/demerzel/issues/60) adopts the new
facts. Pin bumps and user configuration migration stay explicit changes in
their owning repositories.

The global adapter navigation line stays hand-written to preserve its output.
A new adapter may need navigation pointers, but no renderer or validator
change. Multiple models per capability and the `agy` adapter remain in
[#29](https://github.com/faelplg/radiant/issues/29); vendor constraints remain
in [#64](https://github.com/faelplg/radiant/issues/64).

## Verification

The [golden tests](../../tests/test_routing_resolution.py) cover every example
rule and default at each floor, with and without a browser requirement, for
schema 1, folded schema 2 and both commands' stdout. Synthetic rules prove
fallback and refusal behavior. Mutation proofs, source probes and byte
comparisons are recorded in TC-0005 section 16.

The immutable schema 1 fixture is historical test evidence. Its model-ID
scan exclusion was clarified by the orchestrator after a contract inconsistency
was found; the owner must confirm that clarification at review. Both baseline
byte comparisons remain required.

## Out of scope

- Consumer edits, pin bumps and the owner's routing file.
- A schema conversion command or public resolve command.
- Vendor constraints, the `agy` adapter and multiple models per capability.
- Changes to the global block, agent templates or capability maps.
