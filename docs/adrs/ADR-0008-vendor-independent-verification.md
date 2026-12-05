# ADR-0008: vendor-independent verification

- Date: 2026-12-05
- State: `accepted` owner decisions on 2026-12-04; Build awaiting acceptance
- Owner: Fael
- Originating Radiant revision: `b0a905a943161d46f187a01614bc919d2cdac92d`
- Implementation: [TC-0009](../plans/TC-0009-cross-vendor-verification.md), issue [#64](https://github.com/faelplg/radiant/issues/64)
- Extends: [ADR-0004](ADR-0004-routing-policy-and-resolution.md), routing facts and resolution

## Intent

Make cross-vendor model critique and the second opinion on model-written plans
and Task Contracts an explicit, checked practice. Preserve Article XIV:
shared policy compares opaque facts; adapters alone declare vendor values.

## Context and constraints

Article VIII separates creation and critique when that increases confidence.
The owner's routing already seeks a different-vendor critic, but a different
harness or CLI does not establish that difference. `agy` and `agy-claude`
share a CLI with different model vendors; `agy-claude` and `claude-code` have
different CLIs with the same vendor. A Build can also span vendors after an
escalation. The resolver previously had no author input.

ADR-0005 defines one model family per adapter, making a single vendor fact
well defined. Existing Demerzel readers ignore extra declaration and folded
rule keys; they remain compatible but cannot enforce the new policy until
Demerzel adopts it. Schema 1, renders, capability maps and the global block
must stay unchanged.

## Options considered

The owner chose option A for all six questions in TC-0009 section 18:

1. Refuse same-vendor resolution dynamically, rather than a static
   `independent_of` pairing or both checks. Runtime authors include actual
   escalation contributors, which static candidate lists cannot establish.
2. Require `vendor` in each adapter declaration, rather than make it optional
   or put a vendor map in user routing. A missing fact fails validation.
3. Add `plan-second-opinion`, rather than mark all large reads independent or
   rely only on prose. Reads without an author do not need invented authors.
4. Add `agy` after `agy-claude` in `critique`, rather than keep only the latter
   or add a third candidate. The existing preferred critic remains first,
   while any single-vendor Build can obtain a different-vendor critic.
5. Permit a recorded, owner-approved exception for one contract, rather than
   prohibit it absolutely or let the orchestrator choose it. Approval precedes
   direct dispatch and remains visible in provenance and the Completion report.
6. Track living-page upkeep immediately after merge, rather than leave its
   timing open or prepare a parallel page PR before merge. This is separate
   work in the owning repository, with Prod's approval per lab planning.

## Decisions

Each `provides.json` declares a required opaque kebab-case `vendor` token for
the organization whose models it maps. Core validation checks the shape, and
resolution compares values only by equality, without a registry, normalization
or special branches for named vendors.

Schema 2 policy rules may carry `independent: true`, and no other value.
Folding retains it. `resolve` accepts `authors=()` naming every contributing
model harness from provenance. Independent rules reject missing or unknown
authors, skip each candidate matching any author's vendor with a diagnostic,
and return `HOLD` if none remains. Ordinary rules and default ignore authors.
No author override is added to resolution.

The example marks exactly `independent-critique` and `plan-second-opinion`.
The former covers any model-written Build or work product, with `agy-claude`
then `agy` at `deep`, still requiring human approval. The latter covers all
model-written plans and Task Contracts, docs-only ones included, using
`wide-reading` at `deep`. `second-opinion` remains for reads and other work;
writing routes remain separate. Human-only work follows Article VIII review
by the owner or a human reviewer, without resolving an independent rule.

The [practice card](../../engineering/practices/cross-vendor-verification.md)
owns the rule and its sole exception. On a resolver `HOLD` or runtime dispatch
failure, the orchestrator takes the evidence to the owner. Only a prior owner
decision naming the contract, harness and reason allows direct dispatch
outside resolution for that contract, with its `owner-exception:` marker and
a matching owner-decision entry. No route changes and no automatic bypass.

## Consequences

Every new adapter must declare a vendor; no Core edit is needed for a new
vendor. A multiple-author Build may exhaust all candidates and hold. The
example's plan second opinion holds for an `agy` author because `wide-reading`
has only that candidate; adding another is a later owner decision. Vendor
diversity reduces one source of correlated judgment but does not guarantee
correctness or statistical independence.

Schema 1 remains supported and unenforced, preserving its validation and
stdout bytes. Demerzel's `route.ts` needs its own follow-up to enforce
`independent`; a pin bump alone does not do so. After merge and with Prod's
approval, the orchestrator tracks that follow-up and living-page upkeep in
their owning repositories. Neither holds this contract open after acceptance.

Golden, exhaustive author-order, diagnostic and card tests, mutation proofs,
Core scans and byte comparisons are recorded in TC-0009 section 16.

## Out of scope

Consumers and pins, the owner's routing file, backend support or dispatch,
a public resolve command, provenance formats, past-verdict checks, schema 1,
capability maps, templates, the renderer and living-page edits in this Build.
