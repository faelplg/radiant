# ADR-0007: family boundary between Radiant, Demerzel and aikm

- Date: 2026-12-04
- State: `accepted` (approved by Rafael on 2026-11-17)
- Owner: Fael
- Originating Radiant revision: `33d3294b23d2f86b4b94f363a3065628498c373a`
- Implementation: issue [#65](https://github.com/faelplg/radiant/issues/65)
- Consolidates: [ADR-0002 section 1](ADR-0002-backend-dispatch-demerzel.md#1-boundaries), [ADR-0003 section 1](ADR-0003-demerzel-independent-core.md#1-boundaries), [integration](../integration.md#aikm-boundary)

## Intent

Establish one canonical source for the boundary between Radiant, Demerzel,
aikm and consumer products, so each repository owns a single, non-overlapping
responsibility and consumers know what they adopt.

## Context and constraints

- Earlier statements of this boundary were scattered across
  [ADR-0002 section 1](ADR-0002-backend-dispatch-demerzel.md#1-boundaries),
  [ADR-0003 section 1](ADR-0003-demerzel-independent-core.md#1-boundaries)
  (including its 2026-11-17 routing ownership decision), and
  [integration](../integration.md) (`#aikm-boundary` and `#demerzel-boundary`).
- Early documents such as
  [thesis section 20](../project-generation-system.md#20-relation-to-aikm) and
  the [Constitution](../../constitution/CONSTITUTION.md) named AIKM v1 (a
  knowledge preservation and retrieval layer) as the initial application.
  Since revision 2 of the AIKM Frame (2026-10-12), that knowledge layer is a
  non-goal.
- Under
  [Article XI](../../constitution/CONSTITUTION.md#article-xi---one-canonical-source-pointers-everywhere-else)
  ("one canonical source, pointers everywhere else"), the family boundary
  belongs in one authoritative record rather than being repeated across
  multiple documents.
- On 2026-12-24 Rafael reinstated the AIKM knowledge layer: the AIKM catalog
  stores the canonical text of fleet knowledge and provides capture, search and
  MCP access, so definitions stop being repeated across projects.

## Options considered

1. Keep the boundary split across ADR-0002, ADR-0003, integration docs, the
   thesis and the Constitution. Rejected: readers must reconcile several files,
   and early AIKM v1 references remain misleading.
2. Consolidate the normative family boundary into ADR-0007 and point other
   documents here. Chosen: establishes one canonical body while preserving
   historical records in earlier ADRs, the thesis and the Constitution.

## Decisions

Approved by Rafael on 2026-11-17:

| Piece | Role in the family | Owns | Does not own |
| --- | --- | --- | --- |
| Radiant | Process and standard | Constitution, cycle, templates, engineering baseline and stack packs, skills, validators, routing policy schema, adapter-owned harness facts | Dispatch runtime, execution state, per-project native harness file generation |
| Demerzel | Judgment-free executor | Dispatching contract units into harness sessions, backend launch mechanics, dispatch log, execution state | Routing policy format, harness facts catalog, work split, acceptance, merge, push, scope changes |
| aikm | Knowledge layer and distribution to harnesses | The canonical text of fleet knowledge in the AIKM catalog (Grok Bot definitions, herdr profiles, product definitions, shared rules); capture, search and read access over MCP for that knowledge; generating, per project, each harness's native files for skills, context and MCP servers | Radiant bodies, cycle evidence, dispatch or execution state |
| Consumer products | Domain repositories (for example, the recipes platform) | Their own `.radiant.json` pin, Frame, Spec, Plan, Profile, Contracts and verification evidence | Radiant Core bodies; they adopt only Radiant |

Key rules:

1. **Radiant is the process and the standard.** Products like the recipes
   platform adopt only Radiant. A product needs neither Demerzel nor aikm to
   adopt Radiant.
2. **Demerzel is the judgment-free executor.** Per the
   [ADR-0003 routing ownership decision](ADR-0003-demerzel-independent-core.md#decisions),
   Demerzel does not define its own routing format: it reads routing policy and
   harness facts from Radiant (adapters and the routing schema). Usage, cost
   and quota data collected by Demerzel is a record only and never changes
   routing on its own; any change to routing policy is made in Radiant.
3. **aikm is the knowledge layer and distributes it.** The AIKM catalog is the
   single body for the fleet knowledge it holds; Grok Bot profiles and project
   files are generated from it. Distributing a pointer or generated file does
   not transfer ownership of Radiant bodies or authorize egress from the
   destination.
4. **Ownership and pointers (one body rule).** This ADR is the canonical owner
   of the family-level boundary between Radiant, Demerzel, aikm and consumer
   products. [ADR-0002 section 1](ADR-0002-backend-dispatch-demerzel.md#1-boundaries)
   and [ADR-0003 section 1](ADR-0003-demerzel-independent-core.md#1-boundaries)
   remain as accepted historical records, while
   [integration](../integration.md#aikm-boundary) (`#aikm-boundary` and
   `#demerzel-boundary`) keeps the operational interface details (pin gate,
   `check_dispatch.py`, `radiant-units`, `.radiant/reports/` and output
   formats). [integration.md](../integration.md), the
   [thesis](../project-generation-system.md#2-role-in-the-ecosystem), the
   [Constitution](../../constitution/CONSTITUTION.md) and the
   [README](../../README.md) point here for the family boundary.

## Consequences

- One canonical document defines how Radiant, Demerzel, aikm and consumer
  products relate.
- [Thesis sections 2 and 20](../project-generation-system.md#2-role-in-the-ecosystem),
  the [Constitution](../../constitution/CONSTITUTION.md) (front matter and
  sections 9 and 10) and the [README](../../README.md) point to this ADR
  without duplicating its body.
- Cross-repository README updates for Demerzel and aikm belong in their own
  repositories.

## Out of scope

- Changing code, validators, schemas, tests or CI.
- Editing the Demerzel or aikm repositories.
- Rewriting historical bodies in ADR-0002, ADR-0003, the thesis or the
  Constitution.

## Amendments

- 2026-12-22 - Rafael approved the AIKM catalog (`faelplg/aikm-catalog`)
  keeping a pointer index of fleet definitions covering Grok Bot profiles,
  herdr profiles, products, language and parent document. The catalog stores
  only pointers and provides no capture, search or retrieval layer. The
  definition bodies stay with their current owners.
  [Approved spec](https://github.com/faelplg/aikm-catalog/issues/7).
- 2026-12-24 - Rafael approved the AIKM catalog storing the full text of fleet
  knowledge as the single source, with capture, search and MCP access,
  superseding the pointer-only scope of the 2026-12-22 amendment. Grok Bot
  profiles are generated from the catalog. Radiant keeps its own bodies;
  `brain/voice.md` remains the voice source and the catalog points to it.
