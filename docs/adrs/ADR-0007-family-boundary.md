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
- On 2026-12-28 Rafael amended the boundary between Radiant, Demerzel and
  Harness Guard. Slicing technical execution into minimal pieces allows cheaper
  models, a single harness per swarm avoids profile, context and measurement
  incompatibility, and Radiant needs credit and quota availability as a policy
  input without giving up routing authority.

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
| Radiant | Process, standard, and task and routing authority | Constitution, cycle, templates, engineering baseline and stack packs, skills, validators, task organization and breakdown, delivery advancement decisions, routing policy schema, execution class assignment and profile selection (resolved profile or deterministic rule per execution class), adapter-owned harness facts | Dispatch runtime, technical execution slicing, execution state, per-project native harness file generation |
| Demerzel | Technical executor without scope or routing judgment | Dispatching authorized units into harness sessions, slicing their technical execution within authorized limits, running each swarm in a single harness using the resolved profile or deterministic rule handed by Radiant, backend launch mechanics, dispatch log, execution state | Task organization and breakdown, routing policy format, execution class assignment, profile or harness selection, harness facts catalog, acceptance, merge, push, scope changes |
| Harness Guard | Credit and quota reporter; approved configuration manager | Reporting credit and quota availability to Radiant; recommending harness configuration and applying it with Rafael's approval | Routing policy, profile selection, automatic routing changes, execution dispatch |
| Harness Gauge | Usage, cost and quota meter | Measuring usage, cost, time and quota locks, showing usage, and reporting those measurements to Radiant as a policy input | Routing policy, profile selection, recommendations, acting on quotas, execution dispatch |
| aikm | Knowledge layer and distribution to harnesses | The canonical text of fleet knowledge in the AIKM catalog (Grok Bot definitions, herdr profiles, product definitions, shared rules); capture, search and read access over MCP for that knowledge; generating, per project, each harness's native files for skills, context and MCP servers | Radiant bodies, cycle evidence, dispatch or execution state |
| Consumer products | Domain repositories (for example, the recipes platform) | Their own `.radiant.json` pin, Frame, Spec, Plan, Profile, Contracts and verification evidence | Radiant Core bodies; they adopt only Radiant |

Key rules:

1. **Radiant is the process, the standard, and the task and routing authority.**
   Products like the recipes platform adopt only Radiant. A product needs
   neither Demerzel nor aikm to adopt Radiant. Radiant organizes and breaks down
   tasks, decides whether a delivery advances, and alone owns routing policy and
   profile selection. Radiant assigns the execution class of each slice and
   passes it to Demerzel with each authorized slice. Radiant hands Demerzel
   either an already-resolved profile or a deterministic rule defined by Radiant
   for each execution class, never a list of options for Demerzel to choose from.
2. **Demerzel is the technical executor, bound by Radiant's policy.** Demerzel
   slices the technical execution within the limits of what Radiant authorized,
   using the resolved profile or deterministic rule provided by Radiant and
   exactly one harness per swarm. It never selects profiles, chooses among
   profile options, creates tasks, changes scope or accepts a delivery. Per the
   [ADR-0003 routing ownership decision](ADR-0003-demerzel-independent-core.md#decisions),
   Demerzel does not define its own routing format: it reads routing policy and
   harness facts from Radiant (adapters and the routing schema). Usage, cost,
   credit and quota data, whether recorded by Demerzel, measured by Harness
   Gauge or reported by Harness Guard, informs Radiant's policy and never
   changes routing on its own.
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

### Boundary rules (R1-R7)

| # | Rule | Violated if |
| --- | --- | --- |
| R1 | Radiant organizes and breaks down tasks, and decides whether a delivery advances. | Demerzel or Harness Guard creates a task, changes its scope or accepts a delivery. |
| R2 | Radiant alone owns routing policy and profile selection. Radiant assigns the execution class of each slice and passes it to Demerzel with each authorized slice, along with either an already-resolved profile or a deterministic rule defined by Radiant for that execution class (never a list of options for Demerzel to choose from). | Demerzel assigns an execution class, chooses among profile options, or a session runs with a profile not resolved by Radiant's policy or deterministic rule. |
| R3 | Demerzel slices only the technical execution of an authorized task. | A slice includes work outside the task or limits Radiant authorized. |
| R4 | Each swarm uses exactly one harness. | Sessions of the same swarm run in two or more harnesses. |
| R5 | Harness Guard reports credit and quota availability to Radiant, and applies harness configuration only with Rafael's approval. | Harness Guard selects a profile, or applies configuration without that approval. |
| R6 | Usage, cost, credit and quota data informs Radiant's policy and never changes routing on its own. | A profile or route changes because of this data without a decision under Radiant's policy. |
| R7 | Harness Gauge only measures usage, cost, time and quota locks. | Its output recommends an action or a profile. |

#### Transition

R1-R7 define the target boundary. Until the migration lands, the operational
contract in `docs/routing.md` and `docs/integration.md` and the current Demerzel
consumer still pass an ordered candidate list and allow different harnesses per
unit. Demerzel resolves the list to the first viable candidate. R1-R7 supersede
that behavior. Follow-up issues track the migration and come after Harness Gauge
v1.1.

- [faelplg/radiant#107](https://github.com/faelplg/radiant/issues/107) updates
  `docs/routing.md` and `docs/integration.md`.
- [faelplg/demerzel#122](https://github.com/faelplg/demerzel/issues/122) covers
  Demerzel consuming the resolved profile with one harness per swarm.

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
- 2026-12-28 - Rafael amended the Radiant, Demerzel and Harness Guard boundary.
  Demerzel may slice technical execution and run a swarm, limited to one
  harness per swarm and using an already-resolved profile or deterministic rule
  defined by Radiant (never choosing from a list of options). Harness Guard
  reports credit and quota availability to Radiant. Task breakdown, profile
  selection and routing remain in Radiant. See key rules 1 and 2 and boundary
  rules R1-R7. Rafael's original wording (pt-BR): "o Demerzel executa o swarm no
  mesmo harness, com perfis definidos pela política do Radiant. o Radiant
  organiza e quebra as tarefas; o Demerzel fatia a execução técnica dentro dos
  limites do que o Radiant autorizou, usando um único harness por swarm."
