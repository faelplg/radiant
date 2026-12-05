# Radiant Task Contract - Radiant - radiant v1.0 / cross-vendor verification

**Contract ID:** `TC-0009`\
**Template version:** `0.4`\
**Project:** `radiant`\
**Iteration:** `radiant v1.0 milestone, issue #64`\
**Status:** `activated` - authorized by the owner on 2026-12-05 at 00:00 America/Sao_Paulo; TC-0009.1 Build complete, awaiting independent critique and acceptance\
**Owner:** `Fael (human); Build by an authorized agent`\
**Risk tier:** `2` - the change adds a required fact to every adapter's `provides.json`, a format that consumers pin and read; adds a policy key to routing schema 2 and its folded output; changes what the reference resolver returns for the rules it marks; and changes routes of the validated example and the Verifier text of the delegation skill. All work is offline and reversible by revert, and the schema 1 protocol, the renderer and the capability maps stay as they are\
**Capability:** `default`\
**Engineering Baseline:** `Radiant Engineering Baseline v0.1`\
**Engineering Profile:** `none`\
**Entry commit:** `b0a905a943161d46f187a01614bc919d2cdac92d` - dedicated worktree and branch `feat/64-cross-vendor-verification`; includes the plan merge and ADR-0007\
**Tracking:** [issue #64](https://github.com/faelplg/radiant/issues/64) (milestone radiant v1.0, due 2026-12-11), which blocks [#54](https://github.com/faelplg/radiant/issues/54) (the v1.0.0 tag); related epic [#30](https://github.com/faelplg/radiant/issues/30), [ADR-0004](../adrs/ADR-0004-routing-policy-and-resolution.md) and [ADR-0005](../adrs/ADR-0005-adapters-sharing-a-harness-cli.md), which both leave vendor constraints to #64; consumer follow-up in faelplg/demerzel, out of scope (section 6)

Routing: the Build, unit TC-0009.1, runs as `radiant-dev` at `standard`,
the build tier, in the orchestrator's own session under that session's
permissions, not as a delegated subagent or a backend dispatch. This is
risk tier 2 with `Network: DENIED`, and
[Access and boundaries](../../skills/radiant-delegation/SKILL.md#access-and-boundaries)
says such a Build runs "in an isolated environment offered by the harness"
or stays "in the orchestrator's session under its permissions". No
document in this repository defines a harness isolation that enforces a
denied network for a `write` profile: the Codex adapter README says
`write` profiles "inherit the session's sandbox". So the second applies.
The intended harness is Codex, so the orchestrator's session for the
Build is a Codex session. That session works in a dedicated git worktree
and feature branch for TC-0009.1, created at the entry commit, as
[delivery flow section 4](../delivery-flow.md#4-build-in-a-git-worktree)
requires; it never builds in the orchestrator's coordinating checkout.
Readback, the byte comparisons and the critique's clean-checkout check all
use that worktree. Each Build round, the first and each fix round, gets
one provenance line in section 16 (section 16 defines it), and the
critique's `authors` are the harnesses those lines record.

The independent critique runs as `radiant-verifier` at
`deep`, on a model from a vendor different from every vendor that wrote
or changed the Build, as section 11 defines: the orchestrator resolves the
`independent-critique` rule with every contributing Build harness in
`authors`. For a Build run only on Codex, `authors` is `codex`, which
selects `agy-claude:deep`; if an escalation also wrote through
`claude-code`, `authors` is `codex` and `claude-code`, which selects
`agy:deep`. Dispatch follows ADR-0002 as corrected: the
orchestrator dispatches directly through herdr today. This contract names no
model ID: it writes `<adapter>:<capability>`, for example `agy:deep`, for the
model an adapter maps that capability to, as
[radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance)
and TC-0005 require. Vendor values appear only in the adapter
declarations of section 5, which belong to the adapters (the edge), never in
the Core.

Activation: authorized by the owner on 2026-12-05 at 00:00
America/Sao_Paulo, as relayed in the own-session Build instruction. The
plan is merged and the real entry commit is recorded above. The section 18
answers remain the record of the earlier planning decisions. This plan, written on
`claude-code:deep`, received two read-only critique rounds on the Codex
harness, a vendor different from its author's, before the answers; their
findings were addressed in commits `907d0fe57292bdabe43fd8505260d1ce8ab7bdcf` and `1fab65f469f218eeb3a1cb3ce3278e5919c4556d`.

## 1. Objective

> **Radiant states, in one practice card that names no model, vendor or adapter, that a model-written Build is verified, and a model-written plan or Task Contract gets its second opinion, from a vendor different from every vendor that wrote it; each adapter declares the vendor of its models as an opaque fact; a schema 2 routing rule can be marked independent, and the reference resolver then refuses every candidate whose vendor matches an author's and returns `HOLD` when none remains; the validated example marks its critique and plan second-opinion rules and never resolves either to an author's vendor; and the Core reads vendor values only by equality, so no vendor name enters it.**

## 2. Why this task exists

**Source plan/spec:**

- [Issue #64](https://github.com/faelplg/radiant/issues/64), approved by the
  owner on 2026-11-17: "Independent cross-vendor verification and a second
  opinion on plans and Task Contracts are a rule today, but the rule is not
  written down". Done when: "A practice card in engineering/practices/
  states the rule without naming any model or vendor"; "Routing cannot
  resolve a verifier from the writer's vendor, or a check flags it"; "The
  routing example complies"; "It respects Constitution Article XIV (the
  core is independent of model and tool)".
- [Constitution Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence):
  "whoever produces must not be the only entity responsible for confirming
  correctness"; self-assessment "must not be its only basis when
  independence materially increases confidence".
- [Constitution Article XIV](../../constitution/CONSTITUTION.md#article-xiv---the-core-is-independent-of-model-and-tool):
  "A model, provider, IDE, CLI, agent runtime or harness must not become
  Radiant's identity"; "Tool dependencies belong at the edge; principles and
  shared capabilities belong in the core."
- [Delivery flow section 5](../delivery-flow.md#5-independent-critique):
  today "a different-vendor critic is a routing choice set by routing rules,
  not a Core mandate (a practice for cross-vendor critique is tracked in
  issue #64)".
- [Routing, owner routing (2026-11-24)](../routing.md#owner-routing-2026-11-24):
  "Critique: the owner chooses a vendor different from the author's";
  "This routing choice adds no validator rule; vendor constraints belong to
  #64". Plans and Task Contracts get "the second opinion" as "a separate
  unit using the `second-opinion` rule".
- [ADR-0004](../adrs/ADR-0004-routing-policy-and-resolution.md) ("No vendor
  rule ... is introduced"; "vendor constraints remain in #64") and
  [ADR-0005](../adrs/ADR-0005-adapters-sharing-a-harness-cli.md) ("An
  adapter represents one model family on one harness CLI. Several adapters
  may share `cli`; a routing `harness` selects an adapter, not a CLI").
- [radiant-delegation, Verifier](../../skills/radiant-delegation/SKILL.md#verifier):
  "If the verifier's harness becomes unavailable, the human chooses another
  one, different from the one that did the Build". It asks for a different
  harness, not a different vendor.

**Hypothesis or risk reduced:**

- Today the rule lives only in the owner's routing choices and in contract
  prose. Nothing stops a rule, a fallback or an escalation from sending a
  critique to the writer's own vendor. The planning baseline shows two
  concrete gaps: `agy-claude` and `claude-code` are different harnesses with
  the same vendor, so the skill's "different from the one that did the
  Build" is met by a same-vendor critic; and the owner routing lets a bug
  fix switch from `codex` to `claude-code` after two failures, after which
  the example's `independent-critique` ("Critique of a Codex Build") would
  route the critique of a Build that `claude-code` co-wrote to `agy-claude`.
- Shared model lineage is a source of correlated error, which is what an
  independent critique exists to catch (see the card sources in section 5).
  Making the vendor a declared fact and the constraint a resolution rule
  turns that judgment into a checked property.
- What would refute it: the vendor cannot be known per adapter (an adapter
  whose capabilities map to models of different vendors), or the author of
  the work under critique cannot be known at resolution time. Section 3
  shows neither holds today: each adapter is one model family (ADR-0005),
  and the provenance line already records the harness of each backend
  delegation, while the orchestrator knows the harness of its own session.

## 3. Inputs

The agent may assume as input:

- the documents of section 2, [routing](../routing.md),
  [the routing example](../routing.example.json),
  [contracts](../../contracts/README.md), the
  [practice catalog](../../engineering/practices/README.md) and
  [card form](../../templates/practice-card.md),
  [verification](../verification.md) and
  [contributing](../contributing.md);
- `validators/dispatch_formats.py`, `validators/routing_resolution.py`,
  `validators/adapter_facts.py`, `validators/check_dispatch.py`,
  `validators/check_repository.py` and `validators/practice_cards.py`, as the
  code to change or follow;
- `tests/test_routing_resolution.py`, `tests/test_dispatch_formats.py`,
  `tests/test_adapter_facts.py`, `tests/test_repository.py` and
  `tests/test_practice_cards.py`, as the test style to follow;
- the source records for the practice card, confirmed by the orchestrator
  before the Build (section 5), since the Build has no network;
- the owner's answers recorded in section 18.

The owner's `~/.config/radiant/routing.json` is not an input: it lives in
faelplg/dotfiles and is out of scope. Planning did not read it.

Do not infer missing inputs that would materially change the solution.

### Baseline: Radiant at the planning baseline

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py` | `PASS: 80 documents; 649 local links.`, exit 0 |
| `python3 -m unittest discover -s tests` | `Ran 250 tests`, `OK (skipped=1)`, Python 3.13.14 |
| `python3 validators/check_dispatch.py routing docs/routing.example.json` | Exit 0 |

What the code does today, by line, at the planning baseline:

- `validators/dispatch_formats.py:26`: `validate_provides` closes the
  declaration to exactly `provides`, `cli`, `efforts` and `subagents`. There
  is no vendor or family fact.
- `validators/dispatch_formats.py:199`: schema 1 rules take exactly `id`,
  `when`, `use`, `approval` and `why`.
- `validators/dispatch_formats.py:304`: schema 2 rules take `id`, `when`,
  `resolve` and optional `capability`, `approval` and `why`. An unknown key
  is refused.
- `validators/routing_resolution.py:12-28` `fold`: copies `approval` and
  `why` into each folded rule.
- `validators/routing_resolution.py:31-74` `resolve(view, rule_id, floor,
  requires, adapters)`: walks candidates, skipping a missing adapter, an
  uncovered requirement and a capability below the floor. It has no input
  that names the author of the work, so it cannot tell a critique from a
  Build.
- `validators/check_repository.py:84-95` `check_dispatch`: loads every
  adapter's facts and validates `docs/routing.example.json` with
  `validate_routing`.

Adapter facts relevant to the vendor question, read from the files at the
planning baseline (models written as `<adapter>:<capability>`):

| Adapter | `cli` | Model family per its README and ADR-0005 |
| --- | --- | --- |
| `codex` | `codex` | Codex harness models |
| `claude-code` | `claude` | Claude models |
| `agy` | `agy` | Gemini models |
| `agy-claude` | `agy` | Claude models, served through the `agy` CLI |
| `agy-orchestrator` | `agy` | The Gemini Orchestrator model |

So `cli` cannot stand for the vendor: `agy` and `agy-claude` share a CLI but
not a model family, while `agy-claude` and `claude-code` share a vendor but
not a CLI. The harness name cannot stand for it either. The vendor has to be
a fact of its own, which ADR-0005's "one model family" per adapter makes
well defined.

The routing example today: `independent-critique` ("Critique of a Codex
Build", `deep`, `approval: human`) resolves to `agy-claude`; `second-opinion`
("Large reads and second opinions, including the second opinion on plans
and Task Contracts", `deep`) resolves to `agy`; `plans-and-contracts`
resolves to `claude-code`. Issue #64's "routes critique to codex" predates
TC-0007, which moved the critique to `agy-claude`; the immutable schema 1
fixture `tests/fixtures/routing-schema1.json` still routes it to
`claude-code`, as historical evidence. The example's routes are therefore
already cross-vendor for the authors they name, but nothing checks it, and
no route covers the critique of a `claude-code` Build.

Consumer reading, inspected read-only in faelplg/demerzel at `de1d2ebb1981c08414f2e15e1be14e294fadda02`:
`src/radiant/catalog.ts:46-48` reads only `provides` from `provides.json`,
and `src/radiant/validators.ts:158-169` reads only `id`, `use` and
`approval` from each folded rule. Both ignore extra keys, so a new
declaration key and a new folded rule key keep the current pin working; they
also mean Demerzel's own `route.ts` will not enforce the constraint until it
adopts it, which is Demerzel's change (section 6).

## 4. Allowed scope

### Paths allowed to change

This list follows the owner's answers in section 18, all option (A).

```text
engineering/practices/cross-vendor-verification.md
engineering/practices/README.md
adapters/codex/provides.json
adapters/claude-code/provides.json
adapters/agy/provides.json
adapters/agy-claude/provides.json
adapters/agy-orchestrator/provides.json
validators/dispatch_formats.py
validators/routing_resolution.py
docs/routing.example.json
docs/routing.md
docs/delivery-flow.md
docs/adrs/ADR-0008-vendor-independent-verification.md
docs/adrs/ADR-0004-routing-policy-and-resolution.md
skills/radiant-delegation/SKILL.md
tests/test_dispatch_formats.py
tests/test_routing_resolution.py
tests/test_adapter_facts.py
tests/test_repository.py
tests/test_practice_cards.py
docs/plans/TC-0009-cross-vendor-verification.md
```

Limits within those files:

- `docs/adrs/ADR-0004-routing-policy-and-resolution.md`: only one
  `Extended by:` line naming ADR-0008, like the existing ADR-0005 line.
- `docs/delivery-flow.md`: only the independence bullet of section 5.
- `skills/radiant-delegation/SKILL.md`: only the Verifier paragraph, one
  sentence in Dev on the plan second opinion, and `metadata.version` from
  `0.2.3` to `0.2.4`.
- `docs/routing.md`: the adapter facts table, the steps of "How they are
  applied", the schema 2 table, "Folded output", "Note for Demerzel" and a
  dated paragraph after "Owner routing (2026-11-24)". The 2026-11-24 bullets
  stay as the owner's dated record.
- `tests/test_repository.py`: only the valid fixture declaration that must
  gain the new key (`:213`) and new assertions of this contract; the
  deliberately broken declaration at `:185` stays broken as it is.
- `tests/test_dispatch_formats.py`: the in-memory `self.valid` declaration
  of `ProvidesTests.setUp` (`:23-24`) gains `vendor`, plus the new tests of
  this contract. Once the key is required and the fixture still lacks it:
  `test_known_requirement_passes` (`:33`) checks `self.valid` directly and
  fails; `test_missing_and_unknown_keys_fail` (`:42`) still passes, because
  its `assertInvalid` only asks that some error contain the deleted key,
  and it starts covering a missing `vendor` only once the fixture holds the
  key; `test_missing_keys_report_only_the_missing_key` (`:51`) fails,
  because each deletion also reports the missing `vendor`, and covers a
  missing `vendor` once the fixture holds the key.
- `tests/test_adapter_facts.py`: the fixture `provides.json` that
  `AdapterFactsTests.adapter()` writes (`:29-30`) gains `vendor`, plus the
  new tests of this contract. Without it,
  `test_reader_names_file_and_invalid_key` would report `vendor` as well as
  `cli` and stop isolating the `cli` refusal.

New files are staged with `git add` before each full test run:
`tests/test_repository.py` copies only `git ls-files` into its fixture, as
TC-0007 warned.

### Paths read-only

```text
adapters/*/capabilities.json
adapters/*/README.md
adapters/*/agent.template.*
adapters/render_bootstrap.py
adapters/global.template.md
validators/ (every file except dispatch_formats.py and routing_resolution.py)
constitution/
templates/
skills/ (every file except skills/radiant-delegation/SKILL.md)
engineering/ (every file except the new card and the catalog index)
tests/fixtures/routing-schema1.json
tests/ (every file except the five listed above)
docs/adrs/ (every file except ADR-0004's header line and the new ADR-0008)
docs/plans/ (every file except this contract)
docs/history/
README.md
AGENTS.md
the owner's routing.json and dotfiles
Demerzel, AIKM and every other consumer
```

`validators/check_repository.py` stays read-only: it already validates the
example through `validate_routing` and every adapter through
`load_adapters`, so the new rules reach the repository check without a
change there. A Build that needs to change it stops on HOLD.

### External systems allowed

- None for the Build. The orchestrator (Tecbot) confirms the card's source
  records before the Build, and opens the Build PR through `gh` after the
  owner authorizes it.
- After the Build PR merges, and with Prod's approval per lab planning, the
  orchestrator (Tecbot) opens the follow-up issue in faelplg/demerzel
  (section 5, standing decisions) through `gh`, assigned, labeled and added
  to the `lab.fael.tech` project by the global rules. Under answer 6 (A),
  the orchestrator (Tecbot) also opens, at the same time and with the same
  approval, a tracking issue in `faelplg/design-systems` and updates the
  living pages through a PR there (section 5, post-merge upkeep).

### Network

`DENIED` for the Build. The only network use is the orchestrator's: the
source confirmation, the authorized push and PR, and, after the Build PR
merges and with Prod's approval, the post-merge upkeep of section 5.

### Execution units

```yaml radiant-units
units:
  - id: TC-0009.1
    role: radiant-dev
    requires: []
    objective: Run in the orchestrator's own session under its permissions, never as a delegated subagent or backend dispatch, because no documented harness isolation enforces this contract's denied network. Add the vendor fact, the independent rule key and author-aware resolution, mark the example, and write the practice card, ADR-0008 and the documentation changes of section 5, test-first.
    writes: [engineering/practices/cross-vendor-verification.md, engineering/practices/README.md, adapters/codex/provides.json, adapters/claude-code/provides.json, adapters/agy/provides.json, adapters/agy-claude/provides.json, adapters/agy-orchestrator/provides.json, validators/dispatch_formats.py, validators/routing_resolution.py, docs/routing.example.json, docs/routing.md, docs/delivery-flow.md, docs/adrs/ADR-0008-vendor-independent-verification.md, docs/adrs/ADR-0004-routing-policy-and-resolution.md, skills/radiant-delegation/SKILL.md, tests/test_dispatch_formats.py, tests/test_routing_resolution.py, tests/test_adapter_facts.py, tests/test_repository.py, tests/test_practice_cards.py, docs/plans/TC-0009-cross-vendor-verification.md]
    depends_on: []
    done_when: The suite and the repository check pass, every test of new or changed behavior has its failing-before run and every new or changed test, preservation tests included, has its mutation proof recorded in section 16, as sections 11 and 12 define, and the diff stays inside section 4.
  - id: TC-0009.2
    role: radiant-verifier
    requires: []
    objective: "Independent critique of the Build against this contract, issue #64 and section 18, on a model from a vendor different from every vendor that wrote or changed the Build."
    writes: [docs/plans/TC-0009-cross-vendor-verification.md]
    depends_on: [TC-0009.1]
    done_when: The verdict and findings are recorded in section 16 by the orchestrator, with role, capability, harness, full model ID and command in the provenance.
```

TC-0009.1 is declared with the `radiant-dev` profile to state its role and
capability. The orchestrator runs it in its own session under its
permissions, as the routing paragraph explains, so no dispatch operator
or backend receives it.

TC-0009.2 uses the `radiant-verifier` profile at its default `deep`. It is
listed only to declare its role and capability for the orchestrator, who
launches and collects it; never the Build or a dispatch operator. The
profile is registered with `access: write` in
`skills/radiant-delegation/agents.json`, so no harness makes this unit
read-only; as [Access and boundaries](../../skills/radiant-delegation/SKILL.md#access-and-boundaries)
says, a contract boundary on a `write` profile is a package instruction
checked in the readback, not harness enforcement. The boundary here: the
verifier changes no file in the checkout and returns its verdict and
findings; the orchestrator alone writes them into section 16. When it
re-runs a failing-before or mutation check it doubts, it does so only in a
disposable copy outside the checkout (for example a fresh clone or
`git worktree add` at the Build's head in a temporary directory), never
in the checkout itself. Its `writes` names this
contract only because the units format requires a non-empty list, and
that entry is where the orchestrator records, not a permission for the
verifier. Enforcement: before launching it, the orchestrator requires a
clean `git status --porcelain` in the checkout the verifier runs in and
records `git rev-parse HEAD`; after it returns, the orchestrator confirms
the same head, a still clean `git status --porcelain`, an empty
`git diff` and an empty `git diff --cached`; any change is a finding,
reported to Rafael, and the verdict is not accepted until it is resolved.

## 5. Required outputs

1. The practice card `engineering/practices/cross-vendor-verification.md`
   and its row in the catalog index.
2. A `vendor` fact in each of the five `provides.json` files, validated by
   `validate_provides`.
3. The schema 2 rule key `independent`, validated, carried by `fold` and
   enforced by `resolve` through a new `authors` argument.
4. `docs/routing.example.json` with its independent rules marked, and the
   golden tests extended with authors.
5. ADR-0008 recording the decisions of section 18, and the documentation
   changes below.
6. The Build PR, opened by the orchestrator, cites issue #64 with the
   finishing keyword of [delivery flow section 8](../delivery-flow.md#8-pull-request),
   carries the `feat` label and has `faelplg` as assignee.

The post-merge upkeep below is not a contract output and does not hold the
contract open.

Do not create additional artifacts without an observed need.

### The vendor fact

Under answer 2 (A), each `provides.json` gains a required key:

| Adapter | `vendor` |
| --- | --- |
| `codex` | `openai` |
| `claude-code` | `anthropic` |
| `agy` | `google` |
| `agy-claude` | `anthropic` |
| `agy-orchestrator` | `google` |

The value names the organization whose models the adapter's
`capabilities.json` maps, not the CLI's publisher: `agy-claude` runs
through the `agy` CLI but declares the vendor of its Claude models. The
Core treats the value as an opaque kebab-case token: `validate_provides`
checks only that it is present and matches `^[a-z0-9]+(-[a-z0-9]+)*$`, and
`resolve` only compares two values for equality. No Core file holds a
vendor value, and no Core code branches on one. A new adapter declares its
vendor like its `cli`, with no Core edit.

### The independent rule and resolution

- Schema 2 rule: optional `independent`, accepting only `true`, like
  `approval` accepts only `"human"`. Its meaning: the rule routes a critique
  or second opinion, so its candidates must come from a vendor different
  from every author's. Only a rule in `policy.rules` may carry the key;
  `policy.default` names a resolution profile, not a rule, so the default
  path is always non-independent. Schema 1 is
  unchanged (standing decision below). This is answer 1 (A): the constraint
  is a refusal at resolution, not a static check.
- `fold`: copies `independent` into the folded rule, as it copies
  `approval`.
- `resolve(view, rule_id, floor, requires, adapters, authors=())`:
  `authors` names the adapters (harnesses) that wrote the work under
  critique, one or more, because a Build may span harnesses after an
  escalation. For a rule with `independent: true`:
  - `authors` empty raises `ValueError` with the message
    `rule '<rule-id>' is independent and requires authors`, as an unknown
    rule does today: the constraint cannot be checked, so resolution
    refuses rather than guessing;
  - an author that is not a discovered adapter raises `ValueError` with
    the message `rule '<rule-id>': author '<author>' has no adapter`;
  - a candidate whose adapter's `vendor` equals any author's `vendor` is
    skipped with the reason
    `<harness>: same vendor as author <author> in independent rule <rule-id>`,
    so each skip names the harness, the author and the rule, as EB-07 of
    section 8 requires;
  - with no viable candidate the result is `HOLD` with one reason per
    candidate, as today.
  For a rule without `independent`, and for the default (`rule_id`
  `None`), `authors` is accepted and ignored, so an operator may always
  pass it. The returned
  selection keeps its current keys.

### The routing example

Under answers 3 (A) and 4 (A):

- `independent-critique` gains `"independent": true`; its `when` becomes
  "Critique of any model-written Build or other model-written work
  product". Work written by a human alone is outside the rule, as for
  plans below: it has no model author, and `resolve` raises on empty
  `authors`. Its `critique` profile
  becomes `agy-claude`, then `agy`, both inheriting `deep`; `agy-claude`
  stays first, so a Codex Build keeps the owner's 2026-11-24 critic.
- A new rule `plan-second-opinion`, with `when` "Second opinion on any
  model-written plan or Task Contract, docs-only ones included",
  `capability: deep` and `independent: true`, resolves to the existing
  `wide-reading` profile. It covers every model-written plan and Task
  Contract, as the objective and the card say. A plan or Task Contract
  written by a human alone has no model author, so no independent rule
  applies to it and the orchestrator does not resolve one: `resolve` with
  empty `authors` raises `ValueError` by design. Its review follows
  Article VIII, by the owner or a human reviewer, as that contract's
  Independent critique field states. When a human and a model write
  together, `authors` names the model harnesses only.
- `second-opinion` keeps its profile; its `when` becomes "Large reads and
  second opinions on work other than plans and Task Contracts".
- `plans-and-contracts` keeps its `when` ("Planning and non-docs Task
  Contracts") and profile; only its `why` changes, to name
  `plan-second-opinion`. The two rules do not overlap: rules are chosen by
  unit type ([routing](../routing.md#how-they-are-applied), step 1).
  `plans-and-contracts` routes the unit that writes a plan or a non-docs
  Task Contract, and `docs-only` the unit that writes a docs-only one;
  `plan-second-opinion` routes only the separate second-opinion unit on
  any of them, and is the only rule for that unit type.
- No `why` text names a model ID, as
  `test_schema2_example_does_not_copy_adapter_model_ids` already checks.

Expected selections at every floor, by author, which the golden tests
assert (models read from the adapters):

| Rule | Authors | Selection |
| --- | --- | --- |
| `independent-critique` | `codex` | `agy-claude` at `deep` |
| `independent-critique` | `claude-code` | `agy` at `deep` |
| `independent-critique` | `agy-claude` | `agy` at `deep` |
| `independent-critique` | `agy` | `agy-claude` at `deep` |
| `independent-critique` | `agy-orchestrator` | `agy-claude` at `deep` |
| `independent-critique` | `codex`, `claude-code` | `agy` at `deep` |
| `independent-critique` | `claude-code`, `agy` | `HOLD`, two same-vendor reasons |
| `independent-critique` | `codex`, `claude-code`, `agy-orchestrator` | `HOLD`, two same-vendor reasons |
| `independent-critique` | none | `ValueError` |
| `plan-second-opinion` | `claude-code` | `agy` at `deep` |
| `plan-second-opinion` | `codex` | `agy` at `deep` |
| `plan-second-opinion` | `agy-claude` | `agy` at `deep` |
| `plan-second-opinion` | `agy` | `HOLD`, one same-vendor reason |
| `plan-second-opinion` | `agy-orchestrator` | `HOLD`, one same-vendor reason |
| `plan-second-opinion` | none | `ValueError` |

Every `independent-critique` selection carries `approval: human`, as today.
Every other example rule resolves exactly as at the planning baseline, with
and without `authors`.

A docs-only Task Contract written on `agy`, as the `docs-only` rule routes
it, gets `HOLD` from `plan-second-opinion`, because `wide-reading` offers
only `agy`. The orchestrator then takes it to Rafael under answer 5 (A),
as for any resolver `HOLD`. Adding a fallback candidate to `wide-reading`
or a profile of its own for `plan-second-opinion` would be a new owner
decision, not taken here.

### The practice card

`cross-vendor-verification.md`, in the card form, with id
`cross-vendor-verification`, serving EB-03 and EB-02. It states:

- the practice, as its one-sentence summary, verbatim: "A Build is
  verified, and a plan or Task Contract gets its second opinion, by a model
  from a vendor different from every vendor whose model wrote or changed
  it." The body adds that "vendor" is the organization whose models the
  adapter maps, not the CLI or harness that runs them, and that a Build
  co-written through an escalation counts every contributing vendor;
- Applies when: model-written work is accepted on the strength of a
  model-based critique or second opinion, as a Verifier unit or a plan
  second opinion. Work written by a human alone is outside the rule: there
  is no author vendor to differ from, and its review follows Article VIII
  by the owner or a human reviewer;
- Does not apply when: the check is deterministic (tests, validators) or
  the critic is a human; both are Article VIII forms of independence that
  involve no model critique;
- the one exception, under answer 5 (A), stated as the card's own
  sentence, verbatim: "A model critique from an author's vendor is allowed
  only when the owner approves it for one contract, recorded in that
  contract with the reason." The card adds what precedes it: when no model
  from a different vendor can run, either because resolution returns
  `HOLD` (no viable candidate of another vendor is declared) or because
  dispatch fails at run time (quota, outage), the orchestrator does not
  dispatch a same-vendor critic and does not change a route on its own; it
  takes the case to the owner, with the resolver's reasons or the dispatch
  error, and the owner may also choose a human critique, waiting, or a new
  route. The card then states the path of the exception, as the
  exception's second verbatim sentence: "The owner names the harness, the
  contract and the reason before dispatch; the orchestrator dispatches that
  harness for that contract only, outside routing resolution, and its
  provenance line carries `owner-exception:` naming that contract and the
  owner-decision entry that records the harness and the reason." It adds
  the rest of "The owner-approved exception" below in general terms. The
  card states no other exception;
- Violation signals: a verdict or second opinion whose provenance harness
  declares the same `vendor` as an author's, unless its provenance line
  carries the `owner-exception:` marker naming the contract being
  verified, and the named owner-decision entry exists in that contract with
  its reason and names the dispatched harness; a marker that points to no
  recorded decision, to another contract, or to an entry naming another
  harness; an independent rule resolved without authors; a critique rule
  without `independent`;
- Verification: the provenance lines of the author and the critic name
  adapters whose `vendor` facts differ, and the routing rule used is marked
  `independent` and resolved with the authors; or, for a same-vendor
  critic, the provenance line carries the `owner-exception:` marker naming
  the contract being verified, and the named owner-decision entry exists in
  that contract with its reason and names the harness the provenance line
  records. With only one of the two, or a mismatched contract or harness,
  the check fails;
- Source: Constitution Article VIII, plus external records the orchestrator
  confirms before the Build. Candidates: Algirdas Avizienis, "The N-Version
  Approach to Fault-Tolerant Software", IEEE Transactions on Software
  Engineering (1985); John C. Knight and Nancy G. Leveson, "An Experimental
  Evaluation of the Assumption of Independence in Multiversion Programming",
  IEEE Transactions on Software Engineering (1986); Lianmin Zheng et al.,
  "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (2023); Arjun
  Panickssery, Samuel R. Bowman and Shi Feng, "LLM Evaluators Recognize and
  Favor Their Own Generations" (2024). A candidate the orchestrator cannot
  confirm is left out.

The card names no specific model, vendor, adapter, harness or CLI. Its text
speaks of "vendor", "harness" and "adapter facts" only in general.

### The owner-approved exception

Answer 5 (A) keeps one exception. Resolution never grants it: `resolve`
gets no override argument and keeps refusing every same-vendor candidate
of an independent rule, and the orchestrator never chooses the exception
on its own. The path:

1. **Approval.** After a resolver `HOLD` or a runtime dispatch failure
   that the orchestrator took to the owner, the owner, before any dispatch,
   names one contract, one reason and the same-vendor harness to use. The
   orchestrator records it as a dated entry in that contract's owner
   decisions (section 18), from the owner's own message, with the harness
   and the reason.
2. **Dispatch.** For that contract only, the orchestrator dispatches the
   named harness directly, outside `resolve`, at the unit's required
   capability: the role's or the rule's floor, and never below the
   author's, since radiant-delegation rule 2 says "Acceptance never uses a
   capability lower than the author's". It
   changes no routing rule, no `routing.json`, no `docs/routing.example.json`
   and no adapter file; the next contract resolves as before.
3. **Record.** The critique's or second opinion's provenance line carries,
   after its usual fields, the marker `owner-exception: <contract ID>
   section 18 entry <n>`, pointing at that decision. The Completion report
   states the same-vendor critique as a limitation. The marker is text in
   the existing provenance line, defined by the card; it changes no record
   format, and `SKILL.md#provenance`, the validators and
   `docs/output-formats.md` stay unchanged.
4. **Verification.** A same-vendor provenance line passes the card's check
   only when its marker names the contract being verified and the named
   entry exists in that contract with its reason and names the harness the
   provenance line records; with neither, only one, or a mismatched
   contract or harness, it is a violation, as before.

### Documentation

- `docs/routing.md`: the `vendor` row of the adapter facts table; the
  `independent` row of the schema 2 table; a step in "How they are applied"
  stating that the orchestrator passes the author harnesses from the
  provenance of the work under critique; the folded output carrying
  `independent`; in "Note for Demerzel", that its readers ignore both keys
  today and do not enforce the rule until Demerzel adopts it; a dated
  paragraph after the 2026-11-24 owner routing recording this contract's
  example changes.
- `docs/delivery-flow.md` section 5: the independence bullet points to the
  card and the `independent` rule, replacing "not a Core mandate (... tracked
  in issue #64)".
- `skills/radiant-delegation/SKILL.md`: the Verifier's replacement harness
  is chosen "from a vendor different from every author's", pointing to the
  card; Dev says the plan second opinion follows the same card.
- ADR-0008, `vendor-independent-verification`: intent, the facts of section
  3, the options of section 18 with the chosen ones, consequences (schema 1
  unenforced, Demerzel follow-up, every new adapter declares a vendor) and
  out of scope. ADR-0004 gains `Extended by: ADR-0008`. ADR-0008 takes the
  next free number: ADR-0007 is the family boundary of issue #65, merged
  on main at `ff08dff1d8bdb764efb26d2591daf3e62c9a866e`, which the entry commit includes.
- `docs/routing.md`'s dated paragraph, under answer 4 (A), records on
  2026-12-04 that `independent-critique` now covers the critique of any
  Build, with `agy` as the second candidate after `agy-claude`, and that
  the plan second opinion uses the new `plan-second-opinion` rule.
- `skills/radiant-delegation/SKILL.md` and `docs/delivery-flow.md` point to
  the card for the owner-approved exception of answer 5 (A) and repeat no
  more of it.

### Post-merge upkeep

Outside the contract, after the Build PR merges, and with Prod's approval
per lab planning, the orchestrator (Tecbot):

- opens the follow-up issue in faelplg/demerzel to enforce `independent` in
  its `route.ts` (standing decision below);
- under answer 6 (A), opens a tracking issue in `faelplg/design-systems`
  and updates the map, glossary and use case pages through a PR there that
  cites it.

Each issue is assigned to `faelplg`, carries its type label and is added to
`lab.fael.tech`. The contract reaches `DONE` at Build acceptance, as
[delivery flow section 7](../delivery-flow.md#7-contract-done) requires;
this upkeep never holds it open.

### Standing decisions

These are the author's choices where the issue, the ADRs or the code
already settle the question. They are not owner decisions; each stands
unless the owner overturns it in the review of this plan.

| Decision | Choice | Basis |
| --- | --- | --- |
| Vendor granularity | One `vendor` per adapter, not per capability | ADR-0005: "An adapter represents one model family on one harness CLI"; a per-capability value would contradict it |
| Vendor identity | Equality of opaque tokens; no list of vendors in the Core | Article XIV; issue #64's "without naming any model or vendor" |
| Schema 1 | Unchanged: no `independent` key, no enforcement | ADR-0004: schema 1 keeps "their validation and output protocol"; its `check_dispatch.py routing` output stays byte for byte; the owner's file migrates to schema 2 |
| Author source | The harnesses in the provenance lines of the work under critique, passed by the orchestrator | radiant-delegation: provenance records each delegation with harness in backend dispatch; rule 4 keeps acceptance with the orchestrator |
| Rule key over role | The constraint follows a policy key, not the `radiant-verifier` role | Article VIII asks for independence "when that increases confidence"; the role also runs deterministic checks; what happens when no other vendor is available is answer 5 (A) |
| ADR | A new ADR-0008 rather than an amendment | It adds a fact key and a policy key with consumer impact: the `adr` practice's "costly to reverse" |
| Demerzel | No change here; after the Build PR merges, and with Prod's approval per lab planning, the orchestrator (Tecbot) opens a follow-up issue in faelplg/demerzel to enforce `independent` in its `route.ts` | ADR-0003 and AGENTS.md: a consumer's work is handled in its repository |

## 6. Non-goals

This task must **not**:

- change Demerzel, AIKM or another consumer, or their pins;
- change the owner's `~/.config/radiant/routing.json` or faelplg/dotfiles;
- change routing schema 1, its validation, its command output or the
  immutable fixture `tests/fixtures/routing-schema1.json`;
- change a `capabilities.json`, an adapter README or template, the renderer
  or the global block;
- name a model, vendor, adapter, harness or CLI in the practice card, or a
  vendor value in any Core file (`validators/`, `skills/`, `constitution/`,
  `engineering/`, `templates/`);
- add a public resolve command, a provenance or verdict format change, or a
  check of past verdicts. This does not cover the card's `owner-exception:`
  text marker on a same-vendor provenance line (section 5, "The
  owner-approved exception"): `SKILL.md#provenance`, the validators and
  `docs/output-formats.md` stay unchanged;
- change the Task Contract template or its version;
- route Copilot or `cursor-agent`, which stay non-adapter tools;
- update the living pages in `faelplg/design-systems` within the
  contract: under answer 6 (A) they are post-merge upkeep (section 5), and
  the Build never touches that repository.

Finding an improvement outside this scope does not authorize implementing it.

Record it as an observation or a Learn Back candidate.

# 7. Functional requirements

- [x] Each adapter's `provides.json` declares `vendor`; `validate_provides` refuses a missing key, a non-string, an empty value and a value outside the kebab-case pattern, naming the key.
- [x] `agy` and `agy-claude` share `cli` but differ in `vendor`; `agy-claude` and `claude-code` differ in `cli` but share `vendor`.
- [x] Schema 2 accepts `independent: true` on a rule and refuses any other value, naming the rule; schema 1 still refuses the key as unknown.
- [x] `fold` carries `independent` into the folded rule and `check_dispatch.py routing` prints it.
- [x] `resolve` on an independent rule skips each candidate sharing a vendor with any author, with its reason, and returns `HOLD` when none remains.
- [x] `resolve` on an independent rule raises `ValueError` without authors, and for an author that is not a discovered adapter.
- [x] `resolve` on a rule without `independent`, and on the default (`rule_id` `None`) with authors whose vendor matches the default candidate's, returns the same selection with or without authors.
- [x] The example marks exactly `independent-critique` and `plan-second-opinion` as independent, and resolves as the table of section 5.
- [x] In the example, `independent-critique` has the model-written `when` of section 5, `plan-second-opinion` has the `when`, `capability`, `independent` and `resolve` of section 5, `second-opinion` has the narrowed `when` of section 5, and `plans-and-contracts` keeps its `when` and profile.
- [x] For every independent rule of the example, every floor and every nonempty set of discovered adapters as authors, passed in every order, the selection's vendor differs from every author's, or the result is `HOLD`.
- [x] The practice card passes the card checks, is indexed, states the summary sentence, the exception sentence and the exception-path sentence of section 5, and names no model ID, vendor value, adapter name or CLI read from the adapters.
- [x] No Core file names a vendor value read from the adapters, and `resolve` treats two vendor tokens as the same vendor only when they are equal, with no case folding, whitespace normalization or prefix match.

# 8. Engineering Check

| Baseline                          | Status           | Application in this task | Evidence          |
| --------------------------------- | ---------------- | ------------------------ | ----------------- |
| EB-01 Deliberate complexity       | `REQUIRED`       | One fact key, one optional policy key and one resolver argument; no new command, file type or schema | `git diff --stat` against section 4; review |
| EB-02 Correctness and contracts   | `REQUIRED`       | Independence holds for every author set the example can produce; an unknowable author refuses instead of guessing; schema 1 bytes hold | Golden and property tests; byte comparison of section 11 |
| EB-03 Verification and tests      | `REQUIRED`       | Test-first, with failing-before runs and one mutation per regression test | Section 11; section 16 records |
| EB-04 Security and privacy        | `N/A`            | No secret, network or permission boundary changes | - |
| EB-05 Maintainability             | `REQUIRED`       | A new adapter or vendor arrives as data; the Core never lists vendors | Core vendor scan; `solid-ocp` review |
| EB-06 Dependencies                | `REQUIRED`       | Standard library only | Diff review |
| EB-07 Diagnosis                   | `REQUIRED`       | Each skipped candidate and each refusal names the rule, harness and author | Tests asserting the messages |
| EB-08 Experience and efficiency   | `APPLICABLE`     | An operator learns from `routing.md` how to pass authors, and why a critique HOLDs | Readback against section 5 |

### Practices

| Practice | Serves | Why it applies here | Evidence |
| --- | --- | --- | --- |
| `test-strategy` | EB-03 | The rule is proven at the resolver, the validator, the command and the repository check | Section 11 |
| `tdd` | EB-03 | Every expected selection and refusal is known before the code, in section 5 | Failing-before runs in section 16 |
| `solid-ocp` | EB-05 | Vendors vary as adapter data on a fixed resolver | No vendor literal in `validators/` |
| `adr` | EB-01 | A fact key and a policy key that consumers pin are costly to reverse | ADR-0008 |

# 9. Project-specific constraints

Taken from `AGENTS.md` and the earlier contracts:

- Python 3.9+, standard library only.
- English, plain hyphen, no em or en dash, no horizontal dividers in new text.
- Model IDs only in `adapters/*/capabilities.json` and in reports; tests read
  models and vendors from the adapters and never copy a model ID, vendor
  value or vendor name that an adapter declares. Invented tokens that no
  adapter declares and that name no real vendor, such as `acme`, are
  allowed in in-memory fixture adapters only, as the Article XIV row of
  section 11 uses them.
- No absolute personal path in any Markdown file.
- Commits follow Conventional Commits with no agent co-author and no
  closing keyword; only the Build PR description finishes issue #64.

# 10. Dependency policy

### New runtime dependency allowed?

`NO`

# 11. Verification plan

## Automated

```text
python3 validators/check_repository.py
python3 -m unittest discover -s tests -v
python3 validators/check_contract.py docs/plans/TC-0009-cross-vendor-verification.md
python3 validators/check_dispatch.py units docs/plans/TC-0009-cross-vendor-verification.md
python3 validators/check_dispatch.py routing docs/routing.example.json
git diff --check
git diff --cached --check
```

Every command exits 0. Stage new files with `git add` before the full test
run (section 4).

## Byte comparisons

Saved at the entry commit, before the first change, outside the tree, and
compared at the end with `cmp`; all must be identical:

- `python3 validators/check_dispatch.py routing tests/fixtures/routing-schema1.json`
  stdout (schema 1 protocol);
- `python3 adapters/render_bootstrap.py --adapter codex --agents-dir <new dir>`
  and the same for `claude-code`, compared with `diff -r`, and
  `python3 adapters/render_bootstrap.py` alone (the new declaration key must
  not reach a render).

## Focused verification

Criteria 1 to 6 of section 12 map to the named tests below. The other
items of section 12 are process and evidence gates, verified by the
commands of "Automated", the byte comparisons, the section 16 records and
the readback, not by tests. For each test:

1. **Failing-before, for new or changed behavior.** Write the test first
   and run it against the code as it stands; record the command and the
   failing line in section 16. A test of new or changed behavior that
   passes before its code exists is rewritten until it fails for the reason
   it names. A preservation test, marked "(preservation)" below, asserts
   behavior that must not change, such as schema 1 refusing `independent`;
   it may pass before, and section 16 records that it did.
2. **Mutation proof, for every new or changed test.** Preservation tests
   included: after the commit that makes it pass, apply the mutation named
   below, one at a time; see the named test fail; restore with
   `git checkout -- <file>`; see the suite pass. Commit before mutating,
   and gate each step on the exit code, never on reading output alone.

| Criterion | Tests (file) | Failing before because | Mutation that must fail it |
| --- | --- | --- | --- |
| 1 Card | card exists, passes `validate_card`, is indexed and names no model ID, vendor value, adapter name or CLI value read from the adapters; its summary sentence, compared after case folding and whitespace normalization, contains each obligation of section 5: "a build is verified", "a plan", "task contract", "second opinion" and "different from every vendor whose model wrote or changed it"; the card also contains the exception sentence and the exception-path sentence of section 5, each compared after whitespace normalization (`test_practice_cards.py`) | The card file does not exist | Insert one adapter's `vendor` value into the card; then, separately, an adapter name; one model ID read from a `capabilities.json`; and a `cli` value that is no adapter name (`claude-code`'s); delete the index row (the repository check must fail); delete "A Build is verified, and"; delete "a plan or"; delete "or Task Contract"; replace "every vendor whose model wrote or changed it" with "the author's vendor"; replace "wrote or changed" with "wrote"; replace "only when the owner approves it for one contract" with "when needed"; delete "before dispatch"; delete "outside routing resolution"; delete "carries `owner-exception:` naming that contract and the owner-decision entry that records the harness and the reason"; replace "naming that contract" with "naming a contract"; delete "that records the harness and the reason" |
| 2 Vendor fact | missing, non-string, empty and non-kebab `vendor` refused with the key named (`test_dispatch_formats.py`); every adapter declares one; the two `cli`/`vendor` relations of section 7 (`test_adapter_facts.py`); fixture adapter passes with a vendor (`test_repository.py`) | The validator does not know the key; the declarations lack it | Drop `vendor` from the required keys; accept a non-string value; accept an empty value; drop the kebab-case pattern check (each fails its own refusal test); set `agy-claude`'s value equal to `agy`'s (the differ relation fails); set `agy-claude`'s value to a token no other adapter uses (the shared relation with `claude-code` fails) |
| 2 Fixtures | `test_known_requirement_passes` with `self.valid` including `vendor` (`test_dispatch_formats.py`); a new test that the unmodified fixture adapter of `AdapterFactsTests.adapter()` reads with no error (`test_adapter_facts.py`); `FixtureAdapterTests` passes with `vendor` in its facts (`test_repository.py`) | Once the key is required, each fixture lacks it and its test fails | Delete `vendor` from `self.valid`; from the `adapter()` fixture; from the `FixtureAdapterTests` facts (each named test fails) |
| 3 Resolution refusal | same-vendor skip with its exact reason of section 5, which names the harness, the author and the rule ID; `HOLD` when all are skipped; mixed authors; missing authors and unknown author raise with their exact messages of section 5, each naming the rule ID; non-independent rules ignore authors; the default, called as `resolve(view, None, floor, [], adapters, authors=[<adapter of the default candidate>])`, returns the same selection as without authors, though the author shares the candidate's vendor (`test_routing_resolution.py`) | `resolve` takes no `authors` argument | Remove the vendor skip; compare harness names instead of vendors (the `agy-claude` author against a `claude-code` candidate must fail); check only the first author; accept an empty `authors`; skip an unknown author instead of raising (the unknown-author test fails); drop the rule ID from the skip reason, then from each `ValueError` message (each message test fails); apply the skip to non-independent rules; apply the independent filter to the default path (the default test fails) |
| 3 Rule key | `independent: true` accepted; `false`, `"true"`, `1` refused naming the rule; `fold` carries it (`test_dispatch_formats.py`, `test_routing_resolution.py`) | Schema 2 refuses the key as unknown | Accept any truthy value; drop `independent` from `fold` |
| 3 Schema 1 (preservation) | a schema 1 rule with `independent` is refused as an unknown key (`test_dispatch_formats.py`) | May pass before: schema 1 already refuses it | Add `independent` to schema 1's `RULE_KEYS` |
| 4 Example | the golden table of section 5 through `fold` and through the command; the property test over every independent rule, every floor and every nonempty subset of the discovered adapters as authors (31 sets for five adapters), each passed in every order; exactly the two marked rules (`test_routing_resolution.py`) | The example marks no rule and has no `plan-second-opinion` | Remove `independent` from `independent-critique`; put `agy` first in the `critique` profile; make `resolve` ignore authors after the second (`authors[:2]`) |
| 4 Rule texts | in the example, `independent-critique` has exactly the model-written `when` of section 5; `plan-second-opinion` has exactly the `when`, `capability: deep`, `independent: true` and `resolve: wide-reading` of section 5; `second-opinion` has exactly the narrowed `when` of section 5; `plans-and-contracts` keeps its baseline `when` and `resolve` (`test_routing_resolution.py`) | The example has no `plan-second-opinion`, `second-opinion` still names plans and Task Contracts, and `independent-critique` still says "Critique of a Codex Build" | Delete "model-written" from the `independent-critique` `when`; restore the baseline `second-opinion` `when`; put "non-docs" back into the `plan-second-opinion` `when`; change `plans-and-contracts`' `when` |
| 5 Article XIV | every vendor value read from the adapters is absent, case-insensitive and word-bounded, from `validators/`, `skills/`, `constitution/`, `engineering/` and `templates/` (`test_adapter_facts.py`); equality only, black-box: `resolve` over in-memory fixture adapters whose opaque `vendor` tokens are invented, with an independent rule and one author of vendor `acme`, skips a candidate of vendor `acme` and selects, each in its own case, candidates of vendor `Acme`, `acme ` (trailing space), `acme-labs` and `ac`, since none equals `acme` (`test_routing_resolution.py`) | No adapter has a `vendor` to read; `resolve` takes no `authors` argument | Add a branch on one vendor literal to `routing_resolution.py`; compare vendors after case folding (the `Acme` case fails); after stripping whitespace (the `acme ` case fails); by prefix in either direction (the `acme-labs` and `ac` cases fail) |
| 6 Unchanged rest (preservation) | every non-independent example rule resolves (harness, capability, model, effort, approval) as at the planning baseline, `second-opinion` included, since only its `when` changes; `test_fold_matches_baseline_except_schema_and_why` and the schema 1 golden table stay green unchanged. That test compares only the rules of the schema 1 fixture other than `independent-critique` (`build`, `bug-fix`, `frontend`, `plans-and-contracts`), dropping `why`; `second-opinion` and `plan-second-opinion` are not in the fixture, so the intentionally changed `second-opinion` `when` is outside it and is asserted by the "4 Rule texts" row instead | May pass before: it asserts what must not change | Change the `implementation` profile's effort; the golden table must fail. Change `plans-and-contracts`' `when`; `test_fold_matches_baseline_except_schema_and_why` must fail |

The property test of criterion 4 enumerates authors from the discovered
adapters, every nonempty subset in every order, so no author position is
privileged and a new adapter joins it without a test edit. Tests read vendor
values and model IDs from the adapters and assert relations; they never
copy a vendor value, vendor name or model ID that an adapter declares. The
only literal tokens are the invented ones of the Article XIV row, which no
adapter declares, name no real vendor and live in in-memory fixture
adapters only (section 9).

## Readback

After execution:

- reopen every changed file and compare it with section 5 and the answers of
  section 18;
- run the example's two independent rules by hand through `resolve` for
  each author of the table in section 5 and compare with it;
- confirm, as section 4 states, that the critique TC-0009.2 left the
  checkout unchanged: clean `git status --porcelain` before the launch,
  then the same head, a still clean `git status --porcelain`, an empty
  `git diff` and an empty `git diff --cached`;
- confirm that no path outside section 4 changed, against the entry commit,
  including committed, staged, unstaged and untracked changes
  (`git diff --name-only <entry>..HEAD` and `git status --porcelain`).

## Independent critique

`REQUIRED`

- Unit TC-0009.2, `radiant-verifier` at `deep`, independent of the author as
  [Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence)
  requires: neither the Build session nor the session that wrote this
  contract. It runs on a model from a vendor different from every vendor
  that wrote or changed the Build: the orchestrator resolves
  `independent-critique` with every contributing Build harness in
  `authors`: the deduplicated harness values of every TC-0009.1
  provenance line in section 16, the first round and each fix round. For a Build run only on Codex that
  is `codex`, which selects `agy-claude:deep`; with `codex` and
  `claude-code`, it selects `agy:deep`. This is the
  first critique this contract's own rule routes. If no model from a
  different vendor can run it, the orchestrator follows answer 5 (A) and
  takes the case to Rafael; it never dispatches a same-vendor critic on its
  own. Only if Rafael approves the exception for TC-0009, recorded in
  section 18 with the reason and the harness, does the orchestrator
  dispatch that harness directly, outside `resolve`, with the
  `owner-exception:` marker in the provenance line and the limitation in
  section 16, as section 5 "The owner-approved exception" defines.
- It checks the result against this contract, issue #64's done-when and the
  owner's answers in section 18; re-runs the failing-before and mutation
  steps it doubts, only in a disposable copy outside the checkout, leaving
  the checkout untouched (section 4); and searches the Core for any vendor
  value.
- Launched and collected by the orchestrator, never by the Build. The
  orchestrator records role, capability, harness, full model ID and command
  in the Completion report's provenance.
- External prerequisites: the chosen harness installed and authenticated on
  the owner's machine, with quota.

# 12. Acceptance criteria

The task can only be declared `DONE` when:

- [ ] `engineering/practices/cross-vendor-verification.md` states the rule for Builds and for plans and Task Contracts, counting every contributing vendor, and the owner-approved exception of answer 5 (A) with its path (approval before dispatch, direct dispatch outside resolution, `owner-exception:` marker), as the content test of section 11 shows; passes the card checks, is indexed, and names no model ID, vendor value, adapter name or CLI read from the adapters (issue #64, criterion 1);
- [ ] each of the five adapters declares a validated `vendor`, and the two relations of section 7 hold (criterion 2);
- [ ] the reference resolver refuses, for a rule marked `independent`, every candidate sharing a vendor with any author, returns `HOLD` when none remains, and refuses to resolve such a rule without authors (issue #64, criterion 3);
- [ ] `docs/routing.example.json` marks its critique and plan second-opinion rules as independent, gives `plan-second-opinion` and `second-opinion` the `when` texts of section 5 so that every model-written plan and Task Contract, docs-only ones included, has a second-opinion rule, and resolves as the table of section 5, and the property test shows no independent rule of the example resolves to an author's vendor for any nonempty author set in any order (issue #64, criterion 4);
- [ ] no file under `validators/`, `skills/`, `constitution/`, `engineering/` or `templates/` names a vendor value, and the resolver compares vendors only by equality (issue #64, criterion 5, Article XIV);
- [ ] every non-independent example rule resolves (harness, capability, model, effort, approval) as at the entry commit, `second-opinion` included since only its `when` changes; `test_fold_matches_baseline_except_schema_and_why` stays green; and the schema 1 command output and the `codex` and `claude-code` renders and global block are the entry commit's, byte for byte (criterion 6);
- [ ] every test of new or changed behavior has its failing-before run recorded in section 16, and every new or changed test, preservation tests included, has its mutation proof recorded there;
- [ ] `python3 validators/check_repository.py` and `python3 -m unittest discover -s tests -v` pass;
- [ ] all applicable checks in section 11 pass;
- [ ] there was no change outside the Allowed scope;
- [ ] relevant limitations are recorded, including that schema 1 and Demerzel do not enforce `independent`;
- [ ] the final evidence was read, not just presumed from the exit code.

# 13. HOLD conditions

Stop and ask for a decision when:

- the Build would need to depart from an answer recorded in section 18;
- the Build would run as a delegated subagent or a backend dispatch instead
  of in the orchestrator's own session, or would need network: no
  documented harness isolation enforces this contract's denied network
  (routing paragraph);
- no model from a different vendor can run the critique TC-0009.2, because
  resolution holds or dispatch fails: the orchestrator takes it to Rafael
  under answer 5 (A), and dispatches a same-vendor critic only by the path
  of section 5 "The owner-approved exception";
- an adapter cannot declare a single vendor, for example a capability map
  that mixes vendors;
- the change needs `validators/check_repository.py`, the renderer, a
  `capabilities.json`, schema 1, the template or a consumer;
- an existing test outside section 4's limits would have to change for
  reasons other than the new key;
- a card source cannot be confirmed and no confirmed source remains besides
  Article VIII;
- the agent would need to write outside the authorized paths;
- the minimal solution no longer fits the contract.

`HOLD` is a valid result.

# 14. FAIL conditions

Mark `FAIL` when:

- acceptance criteria cannot be met;
- an independent rule of the example resolves to an author's vendor in any
  case the tests enumerate;
- the schema 1 output, a render or the global block changes;
- verification shows a material regression in the existing checks.

Do not disguise `FAIL` as `DONE WITH NOTES`.

# 15. Change budget

The agent may:

- apply the changes of section 5 within the limits of section 4;
- update fixture declarations in tests that must gain `vendor`;
- extend the golden table's row shape to carry authors.

The agent may not, without HOLD:

- change schema 1, the renderer, `check_repository.py`, a capability map or
  the template;
- add a vendor list, a vendor-to-name mapping or any vendor literal to the
  Core;
- add a command, a provenance field or a verdict check; the card's
  `owner-exception:` text marker on a same-vendor provenance line is not
  such a field, and `SKILL.md#provenance`, the validators and
  `docs/output-formats.md` stay unchanged;
- refactor validators or tests beyond what the new key and argument need.

# 16. Completion report

Filled by the Build and the orchestrator after activation.

### Provenance of the own-session Build

[radiant-delegation, Provenance](../../skills/radiant-delegation/SKILL.md#provenance)
records each delegation, one line per round, with role, capability, full
model ID, state and the usage metric, and adds the harness and the dispatch
identifier in backend dispatch. TC-0009.1 is neither a delegation nor a
dispatch, so the orchestrator records it with those same fields and no
new one, one line per round, the first Build round and each fix round:

```text
TC-0009.1 round <n>: radiant-dev, <capability>, <full model ID>, <DONE|HOLD|FAIL>, <usage metric or "no metric defined">, harness <adapter name>, dispatch own-session
```

`harness` is the adapter name of the orchestrator's session for that
round, for example `codex`; `own-session` stands in the dispatch
identifier's place because no dispatch happened. A fix round run in
another harness, in the orchestrator's session or delegated, gets its own
line with that harness. The critique's `authors` are the deduplicated
`harness` values of all TC-0009.1 lines, in any order; a round without a
line is not resolved, and the critique waits until it is recorded.

### Source confirmation (2026-12-05)

Tecbot confirmed all four candidates on 2026-12-05 America/Sao_Paulo,
relayed by the owner in this Build session. None was left out. This resolves
the source prerequisite; no source HOLD remains. The Build has no network
and relies on this supplied confirmation:

1. Algirdas Avizienis, "The N-Version Approach to Fault-Tolerant Software",
   IEEE TSE SE-11(12), 1491-1501, December 1985,
   DOI `10.1109/TSE.1985.231893`; IEEE/ACM bibliographic record.
2. John C. Knight and Nancy G. Leveson, "An Experimental Evaluation of the
   Assumption of Independence in Multiversion Programming", IEEE TSE
   SE-12(1), 96-109, January 1986, DOI `10.1109/TSE.1986.6312924`;
   IEEE/ACM bibliographic record.
3. Lianmin Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot
   Arena", NeurIPS 2023 Datasets and Benchmarks Track, arXiv `2306.05685`,
   DOI `10.48550/arXiv.2306.05685`; arXiv and NeurIPS records.
4. Arjun Panickssery, Samuel R. Bowman and Shi Feng, "LLM Evaluators Recognize
   and Favor Their Own Generations", NeurIPS 2024, arXiv `2404.13076`,
   DOI `10.48550/arXiv.2404.13076`, proceedings DOI `10.52202/079017-2197`;
   arXiv and NeurIPS 2024 records.

### Build execution and failing-before evidence

TC-0009.1 round 1: radiant-dev, standard, full runtime model ID unavailable,
HOLD, no metric defined, harness codex, dispatch own-session.
TC-0009.1 round 2: radiant-dev, standard, full runtime model ID unavailable,
DONE, no metric defined, harness codex, dispatch own-session.

The source prerequisite of round 1 was resolved by the confirmation above;
its active HOLD write-up was discarded at the owner's request. No functional
code was written in round 1. The session identifies the model as GPT-6 but
exposes no exact runtime model ID or counters. The adapter's configured
`standard` ID is `gpt-6.1-sol`; that is configuration evidence, not a claim
about the effective runtime. All contributing Build harnesses so far: `codex`.
No delegation or backend dispatch occurred.

Procedure: `skills/radiant-cycle/SKILL.md` v0.1.6 at entry commit
`b0a905a943161d46f187a01614bc919d2cdac92d`, Execute a delivery mode;
`conventional-commits` for commit messages. Source records are supplied
evidence; no network confirmation was performed by this Build.

Evidence directory outside the tree: `/tmp/tc0009-entry-uirua294`. Before
any edit, four commands with `LC_ALL=C` exited 0: schema 1 routing stdout
saved in `schema1.stdout`, default bootstrap stdout in `global.stdout`,
and `render_bootstrap.py --adapter <adapter> --agents-dir <new-dir>` for
`codex` and `claude-code`, saved in the corresponding directories.

Every test below was written before its implementation. Commands used
`LC_ALL=C python3 -m unittest discover -s tests -p '<file>' -v`, saving the
combined stdout/stderr in the named log. Each red command exited 1; the
subsequent focused green commands exited 0. Fixture migration was a second
red stage after making `vendor` required, before changing fixture facts.

| Log | Failing assertion or exception | Tests covered |
| --- | --- | --- |
| `red-dispatch.log` | Expected `missing 'vendor'`, got no errors; expected vendor-shape diagnostic, got unknown key | `test_vendor_is_required`, `test_vendor_rejects_non_string_empty_and_non_kebab`, `test_vendor_accepts_opaque_kebab_tokens` |
| `red-dispatch.log` | Schema 2 reports unknown `independent`, rather than accepting true or returning the value diagnostic | `test_independent_true_is_accepted`, `test_independent_other_values_are_refused` |
| `red-dispatch.log` | Preservation: already passed before implementation | `test_schema1_refuses_independent_as_unknown` |
| `red-facts.log` | `KeyError: 'vendor'` in declarations | `test_vendor_declarations_and_cli_relations`, `test_core_contains_no_declared_vendor_values` |
| `red-required-fixture-dispatch.log` | `missing 'vendor'` prevents valid fixture acceptance | `test_known_requirement_passes`, `test_missing_keys_report_only_the_missing_key`; fixture-only changes also reach existing refusal tests |
| `red-required-fixture-facts.log` | `ValueError: adapters/fixture-harness/provides.json: missing 'vendor'` | `test_unmodified_fixture_reads` initially passed as preservation, then failed once the key was required |
| `red-required-fixture-repository.log` | `missing 'vendor'`; expected exit 0, got 1 | `FixtureAdapterTests` valid fixture; run used the additional `-k FixtureAdapterTests` |
| `red-routing.log` | Missing `plan-second-opinion` in rule IDs | Both changed schema 2 golden-table tests |
| `red-routing.log` | `KeyError: 'independent'` | `test_fold_carries_independent` |
| `red-routing.log` | `ValueError not raised` | `test_missing_authors_refuses_with_rule` |
| `red-routing.log` | Unexpected `authors` keyword | Same-vendor exact reason, mixed authors, unknown author, ordinary-rule and default preservation with authors, opaque equality, independent golden rows, non-independent example preservation with authors |
| `red-routing.log` | Independent rule set is empty | `test_every_author_subset_in_every_order`, `test_example_rule_texts_and_markers` |
| `red-card.log` | `FileNotFoundError` reading the new card | `test_cross_vendor_card` |

Focused green logs: `green-dispatch.log` (49 tests), `green-facts.log` (11),
`green-routing.log` (29), `green-card.log` (28). `green-full.log` records
272 tests, OK with one skip, exit 0, after staging both new files. Baseline
checks before implementation were 250 tests with one skip and a passing
repository, contract, units and routing check. Mutation proofs follow the
implementation commit, as section 11 requires.

### Mutation evidence

Implementation commit: `ee808b8`; fixture and default preservation follow-up
in `bce0293`. Each mutation was applied alone after its green commit. Every targeted command below exited 1, then
`git checkout -- <mutated-path>` exited 0, then
`LC_ALL=C PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`
exited 0 (272 tests, OK with one skip). No mutation survived and no syntax
or import error was accepted as a proof. Exit codes gated every step.

Runners: `/tmp/tc0009-mutations.py --start 1 --end 53` and
`/tmp/tc0009-mutations-final.py --start 54 --end 56`, executed with Python 3,
with no network. Logs, `mutations.jsonl`, and exact `.patch` files are in the
evidence directory above. For a row's file and each test named in its log,
the targeted command was:

```text
LC_ALL=C PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p <file> -v -k <test>
```

Log prefix is `mutation-NN-<mutation>`; each tested method has
`-<test>.log`, the exact edit has `.patch`, and the restored full suite has
`-restored-full.log`. The index mutation additionally ran
`LC_ALL=C python3 validators/check_repository.py`, exit 1, in
`mutation-05-card-index-repository-check.log`. The mutation table is the
mapping from every new or changed test to its proof, including fixture and
preservation coverage. Schema 1's unchanged golden tests also ran in every
restored suite.

| NN | Mutation (one at a time) | Target test file and test filters, all exit 1 |
| --- | --- | --- |
| 01 | `card-vendor` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 02 | `card-adapter` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 03 | `card-model` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 04 | `card-cli` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 05 | `card-index` in `engineering/practices/README.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 06 | `card-build` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 07 | `card-plan` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 08 | `card-contract` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 09 | `card-all-authors` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 10 | `card-changed` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 11 | `card-exception-approval` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 12 | `card-exception-before` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 13 | `card-exception-outside` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 14 | `card-exception-marker` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 15 | `card-exception-contract` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 16 | `card-exception-record` in `engineering/practices/cross-vendor-verification.md` | `test_practice_cards.py`: `test_cross_vendor_card` |
| 17 | `vendor-required` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_vendor_is_required`, `test_missing_and_unknown_keys_fail`, `test_missing_keys_report_only_the_missing_key` |
| 18 | `vendor-non-string` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_vendor_rejects_non_string_empty_and_non_kebab` |
| 19 | `vendor-empty` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_vendor_rejects_non_string_empty_and_non_kebab` |
| 20 | `vendor-pattern` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_vendor_rejects_non_string_empty_and_non_kebab` |
| 21 | `vendor-opaque-acceptance` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_vendor_accepts_opaque_kebab_tokens` |
| 22 | `vendor-differ-relation` in `adapters/agy-claude/provides.json` | `test_adapter_facts.py`: `test_vendor_declarations_and_cli_relations` |
| 23 | `vendor-shared-relation` in `adapters/agy-claude/provides.json` | `test_adapter_facts.py`: `test_vendor_declarations_and_cli_relations` |
| 24 | `fixture-dispatch` in `tests/test_dispatch_formats.py` | `test_dispatch_formats.py`: `test_known_requirement_passes`, `test_missing_keys_report_only_the_missing_key` |
| 25 | `fixture-facts` in `tests/test_adapter_facts.py` | `test_adapter_facts.py`: `test_unmodified_fixture_reads` |
| 26 | `fixture-repository` in `tests/test_repository.py` | `test_repository.py`: `FixtureAdapterTests` |
| 27 | `same-vendor-skip` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_same_vendor_skip_names_harness_author_and_rule`, `test_mixed_authors_skip_every_candidate` |
| 28 | `harness-instead-of-vendor` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_same_vendor_skip_names_harness_author_and_rule` |
| 29 | `first-author-only` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_mixed_authors_skip_every_candidate` |
| 30 | `empty-authors` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_missing_authors_refuses_with_rule` |
| 31 | `unknown-author` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_unknown_author_refuses_with_rule_and_author` |
| 32 | `skip-reason-rule` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_same_vendor_skip_names_harness_author_and_rule` |
| 33 | `missing-authors-rule` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_missing_authors_refuses_with_rule` |
| 34 | `unknown-author-rule` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_unknown_author_refuses_with_rule_and_author` |
| 35 | `ordinary-rule-filter` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_non_independent_ignores_authors`, `test_non_independent_example_rules_preserved_with_authors` |
| 36 | `default-filter` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_default_ignores_same_vendor_and_unknown_authors` |
| 37 | `independent-truthy` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_independent_other_values_are_refused` |
| 38 | `independent-key-refused` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_independent_true_is_accepted` |
| 39 | `fold-omission` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_fold_carries_independent` |
| 40 | `schema1-accepts-independent` in `validators/dispatch_formats.py` | `test_dispatch_formats.py`: `test_schema1_refuses_independent_as_unknown` |
| 41 | `example-unmark-critique` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_every_author_subset_in_every_order`, `test_independent_golden_rows` |
| 42 | `example-reorder-critique` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_schema2_golden_table`, `test_schema2_command_golden_table`, `test_independent_golden_rows` |
| 43 | `authors-after-second` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_every_author_subset_in_every_order` |
| 44 | `critique-text` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_example_rule_texts_and_markers` |
| 45 | `large-read-text` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_example_rule_texts_and_markers` |
| 46 | `plan-text` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_example_rule_texts_and_markers` |
| 47 | `writer-text` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_example_rule_texts_and_markers`, `test_fold_matches_baseline_except_schema_and_why` |
| 48 | `core-vendor-literal` in `validators/routing_resolution.py` | `test_adapter_facts.py`: `test_core_contains_no_declared_vendor_values` |
| 49 | `equality-casefold` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_vendor_equality_is_opaque` |
| 50 | `equality-strip` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_vendor_equality_is_opaque` |
| 51 | `equality-prefix-candidate` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_vendor_equality_is_opaque` |
| 52 | `equality-prefix-author` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_vendor_equality_is_opaque` |
| 53 | `preserved-effort` in `docs/routing.example.json` | `test_routing_resolution.py`: `test_schema2_golden_table`, `test_schema2_command_golden_table`, `test_non_independent_example_rules_preserved_with_authors` |
| 54 | `fixture-facts-derived` in `tests/test_adapter_facts.py` | `test_adapter_facts.py`: `test_unmodified_fixture_reads` |
| 55 | `fixture-repository-derived` in `tests/test_repository.py` | `test_repository.py`: `FixtureAdapterTests` |
| 56 | `default-singleton-filter` in `validators/routing_resolution.py` | `test_routing_resolution.py`: `test_default_ignores_same_vendor_and_unknown_authors` |

Mutation meanings follow section 11 exactly: card rows remove the named
summary or exception obligation, or insert a token read from adapter facts;
index removes the catalog row. Vendor rows omit the required key, admit the
named malformed value, refuse valid opaque values, or break one declared
relation. Fixture rows remove the newly required key. Resolver rows disable
the skip, compare harnesses instead, truncate authors, weaken refusals or
remove rule IDs from diagnostics. Ordinary-rule and default rows wrongly
activate the filter. The schema 1 row wrongly admits the new key. Example
rows unmark or reorder critique and change the four required `when` texts.
Equality rows normalize or use a prefix instead of equality. The Core row
inserts a branch on a vendor value read from the adapters. The effort row
changes `implementation` from `medium` to `high`.

The final three rows repeat the fixture proofs after replacing invented
vendor literals in disk-based fixtures with values read from adapter facts,
and strengthen the default preservation case with exactly `authors=["codex"]`.
These preservation refinements passed before mutation; no production behavior
changed. `preservation-full.log` records the green 272-test run before their
commit. The final default mutant filters only when authors are supplied, so
the singleton case fails on a same-vendor HOLD against an ordinary selection.

### Exact failing-before locations

The following are test-source lines at the time of the red run, as captured
in the traceback, not inferred from the final file. The full commands and
failure descriptions are in the preceding failing-before table.

| Log | Test | Failing source line |
| --- | --- | --- |
| `red-dispatch.log` | `test_vendor_accepts_opaque_kebab_tokens` | `test_dispatch_formats.py:84` |
| `red-dispatch.log` | `test_vendor_is_required` | `test_dispatch_formats.py:73` |
| `red-dispatch.log` | `test_vendor_rejects_non_string_empty_and_non_kebab` | `test_dispatch_formats.py:78` |
| `red-dispatch.log` | `test_independent_other_values_are_refused` | `test_dispatch_formats.py:315` |
| `red-dispatch.log` | `test_independent_true_is_accepted` | `test_dispatch_formats.py:309` |
| `red-facts.log` | `test_core_contains_no_declared_vendor_values` | `test_adapter_facts.py:50` |
| `red-facts.log` | `test_vendor_declarations_and_cli_relations` | `test_adapter_facts.py:43` |
| `red-routing.log` | `test_independent_golden_rows` | `test_routing_resolution.py:265` |
| `red-routing.log` | `test_non_independent_example_rules_preserved_with_authors` | `test_routing_resolution.py:322` |
| `red-routing.log` | `test_default_ignores_same_vendor_and_unknown_authors` | `test_routing_resolution.py:229` |
| `red-routing.log` | `test_fold_carries_independent` | `test_routing_resolution.py:193` |
| `red-routing.log` | `test_mixed_authors_skip_every_candidate` | `test_routing_resolution.py:202` |
| `red-routing.log` | `test_non_independent_ignores_authors` | `test_routing_resolution.py:222` |
| `red-routing.log` | `test_same_vendor_skip_names_harness_author_and_rule` | `test_routing_resolution.py:196` |
| `red-routing.log` | `test_unknown_author_refuses_with_rule_and_author` | `test_routing_resolution.py:215` |
| `red-routing.log` | `test_vendor_equality_is_opaque` | `test_routing_resolution.py:238` |
| `red-routing.log` | `test_schema2_command_golden_table` | `test_routing_resolution.py:90` |
| `red-routing.log` | `test_schema2_golden_table` | `test_routing_resolution.py:76` |
| `red-routing.log` | `test_every_author_subset_in_every_order` | `test_routing_resolution.py:283` |
| `red-routing.log` | `test_example_rule_texts_and_markers` | `test_routing_resolution.py:297` |
| `red-routing.log` | `test_missing_authors_refuses_with_rule` | `test_routing_resolution.py:209` |
| `red-card.log` | `test_cross_vendor_card` | `test_practice_cards.py:66` |
| `red-required-fixture-dispatch.log` | `test_efforts_refusals` | `test_dispatch_formats.py:95` |
| `red-required-fixture-dispatch.log` | `test_known_requirement_passes` | `test_dispatch_formats.py:34` |
| `red-required-fixture-dispatch.log` | `test_missing_keys_report_only_the_missing_key` | `test_dispatch_formats.py:56` |
| `red-required-fixture-dispatch.log` | `test_missing_subagent_keys_report_only_the_missing_key` | `test_dispatch_formats.py:65` |
| `red-required-fixture-dispatch.log` | `test_subagent_extension_accepts_simple_and_compound_suffixes` | `test_dispatch_formats.py:139` |
| `red-required-fixture-dispatch.log` | `test_subagents_valid_shape_and_null` | `test_dispatch_formats.py:98` |
| `red-required-fixture-facts.log` | `test_unmodified_fixture_reads` | `test_adapter_facts.py:35` |
| `red-required-fixture-repository.log` | `test_fixture_passes_repository_routing_and_rendering` | `test_repository.py:231` |
| `red-required-fixture-repository.log` | `test_fixture_schema2_routing_and_reference_resolution` | `test_repository.py:260` |
| `red-required-fixture-repository.log` | `test_global_block_integration_supports_null_subagents` | `test_repository.py:312` |
| `red-required-fixture-repository.log` | `test_global_block_is_neutral_and_names_every_adapter` | `test_integration.py:316` |
| `red-required-fixture-repository.log` | `test_null_subagents_pass_repository_but_are_not_a_render_choice` | `test_repository.py:286` |

### Build return

**Status:** TC-0009.1 `DONE`; contract acceptance remains `VERIFY`, awaiting
TC-0009.2 and the orchestrator's readback. No independent-critique verdict
is written here. No active HOLD or owner exception remains.

**Changed:** at implementation commit `ee808b8`,
`validators/dispatch_formats.py:26` validates the required opaque vendor fact
and schema 2's true-only key; `validators/routing_resolution.py:12` folds it
and `:31` resolves with all authors. The five adapter declarations carry
vendor facts. `docs/routing.example.json:1` marks exactly the critique and
plan-second-opinion rules with the approved routes and texts.
`engineering/practices/cross-vendor-verification.md:1` and its catalog row
state the rule and single-contract exception; ADR-0008 records the six owner
decisions. ADR-0004 has only its extension line; delivery flow and delegation
have only the authorized wording/version edits. The five allowed test files
cover the behavior and fixture migration. This contract records activation,
supplied source confirmation, evidence and the Build return.

**Verification evidence:** final commands and byte comparison results follow
below. Every independent example rule was also resolved manually for each
section 5 author row, including empty authors, saved in `manual-rows.log`.
The exhaustive property test covers 31 nonempty subsets, 325 orders, two
independent rules and three floors (1,950 resolutions). Both command output
and in-memory folding pass the golden table. All other example routes keep
their selection fields with and without authors.

**Engineering notes:** standard library only; one required fact, one optional
rule key, one optional resolver argument. Vendor values are adapter data,
compared only by equality. Missing facts fail validation. Unknown/missing
authors refuse independent resolution; an exhausted candidate list returns
one diagnostic per candidate. Schema 1 is unchanged. No validator/test
refactor or out-of-scope fix was needed.

**Remaining limitations:** independent critique and final acceptance belong
to TC-0009.2 and the orchestrator. Its clean-checkout before/after evidence is
not claimed by the Build. Exact runtime model ID and usage counters are not
exposed in this session; configured and effective model provenance remain
distinct above. Vendor diversity is no correctness guarantee. Schema 1 and
Demerzel's current resolver do not enforce the policy. The intentionally
single-candidate plan-second-opinion profile can HOLD for its author's
vendor. No availability or quota check occurs during resolution.

**Learn Back candidate:** no new proposal beyond the already authorized
post-merge consumer enforcement and living-page upkeep in section 5. Both
remain with the orchestrator in their owning repositories, subject to the
specified approval. No issue or external system was changed offline.

**Boundary readback:** all 21 changed paths are allowed by section 4. The
read-only paths, schema 1 fixture, renderer, capability maps, consumers and
other checkouts are unchanged. All changed files were reopened against the
contract and section 18; historical owner routing remains intact, followed by
the dated update. Source confirmation was supplied, not independently
browsed. No network, push, PR, merge or delegated agent was used.

### Final local checks

All commands used `LC_ALL=C`; all exited 0. Logs are in the evidence
directory above, with the exact command/exit mapping in `final-checks.json`.

| Command | Result | Log |
| --- | --- | --- |
| `python3 validators/check_repository.py` | Exit 0; 84 documents, 717 local links | `final-check-1.log` |
| `python3 validators/check_contract.py docs/plans/TC-0009-cross-vendor-verification.md` | Exit 0 | `final-check-2.log` |
| `python3 validators/check_dispatch.py units docs/plans/TC-0009-cross-vendor-verification.md` | Exit 0 | `final-check-3.log` |
| `python3 validators/check_dispatch.py routing docs/routing.example.json` | Exit 0 | `final-check-4.log` |
| `python3 -m unittest discover -s tests -v` | Exit 0; 272 tests, OK, one skip | `final-check-5.log` |
| `git diff --check origin/main...HEAD` | Exit 0 | `final-check-6.log` |
| `git diff --check` | Exit 0 | `final-check-7.log` |
| `git diff --cached --check` | Exit 0 | `final-check-8.log` |

Byte comparisons in `byte-comparisons.log`: `cmp` of entry/final schema 1
stdout and the global bootstrap stdout, and `diff -r` of entry/final Codex
and Claude Code subagent directories all exited 0, byte-identical. Their
final outputs use `.final`, `codex-final/` and `claude-code-final/` in the
evidence directory. `manual-rows.log` records 45 direct row/floor checks,
all matching section 5.

An AST comparison against the entry tests confirms that every new or changed
test method has a mutation entry above. Fixture-only changes have their
separate proofs. The boundary check against the entry commit lists exactly
the 21 allowed paths in `boundary.log`; it also confirms no added en/em dash
and no issue-closing keyword in this contract. No additional dependency or
artifact was added to the repository. Acceptance checkboxes remain for the
orchestrator; functional checkboxes reflect the recorded Build evidence.

### TC-0009.1 round 3: F1 fix (2026-12-05)

TC-0009.1 round 3: radiant-dev, standard, full runtime model ID unavailable,
DONE, no metric defined, harness codex, dispatch own-session.

Entry: `137ad8722f40c26fa8875094baacb1bde6c0108d`, clean worktree. The owner
requested this fix round after the independent critique's F1: single-pass
`authors` iterables were exhausted by adapter validation before vendor
comparison, and empty generators bypassed the emptiness guard. This quotes
the supplied finding as the reason for the fix; it records no critique
verdict or independent acceptance. The earlier round's Build return and
checks do not establish correctness for generator authors.

The new `test_single_pass_authors_preserve_skip_and_empty_refusal` in
`tests/test_routing_resolution.py` covers a nonempty generator naming
`claude-code` against the single `agy-claude` candidate, requiring the exact
same-vendor HOLD reason, and an empty generator requiring the exact missing
authors `ValueError`. Before the implementation edit, this command exited 1
with two assertion failures at test-source lines 206 and 209: a same-vendor
selection instead of HOLD, and `ValueError not raised`:

```text
LC_ALL=C python3 -m unittest discover -s tests -p test_routing_resolution.py -v -k test_single_pass_authors_preserve_skip_and_empty_refusal
```

Raw round 3 evidence is outside the tree in `/tmp/tc0009-round3-fkau__hq`;
`failing-before.log` contains both failures. The implementation materializes
`authors` to a tuple inside the independent branch, before the emptiness
check, treating `None` as empty. Adapter validation and every candidate's
vendor comparison then share that sequence. Ordinary rules and default still
ignore authors. No other behavior or file is changed for F1.

W1 is left unchanged: the standalone reference-library signature paragraph
in `docs/routing.md` follows the numbered steps, while section 4 permits
only the steps of "How they are applied", not that paragraph. Step 4 already
documents `authors=()`. The owner requested no scope expansion for W1.

Procedure: radiant-cycle v0.1.6, Execute a delivery mode, and
conventional-commits. Runtime model ID and usage counters remain unavailable
from this session interface, as recorded for the earlier rounds. All Build
author harnesses remain `codex`. Mutation and final check evidence follow.

Round 3 implementation commit: `79a801c3685b0c72148a25a77f63d30c218a47db`.
The focused regression passed afterward (exit 0, `green-focused.log`).
After that green commit, mutation removed only
`authors = () if authors is None else tuple(authors)` from the resolver.
The same focused command above exited 1 with both named subcases failing
again (`mutation.log`, exact edit in `mutation.patch`).
`git checkout -- validators/routing_resolution.py` exited 0, restored bytes
matched the committed implementation, and
`LC_ALL=C PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`
exited 0: 273 tests, OK with one skip (`restored-full.log`). Every step was
gated on its exit code. Runner: `python3 /tmp/tc0009-round3-mutation.py`.

All requested local checks used `LC_ALL=C` and exited 0:

| Command | Result | Round 3 log |
| --- | --- | --- |
| `python3 validators/check_repository.py` | Exit 0; 84 documents, 717 local links | `final-check-1.log` |
| `python3 validators/check_contract.py docs/plans/TC-0009-cross-vendor-verification.md` | Exit 0 | `final-check-2.log` |
| `python3 validators/check_dispatch.py units docs/plans/TC-0009-cross-vendor-verification.md` | Exit 0 | `final-check-3.log` |
| `python3 validators/check_dispatch.py routing docs/routing.example.json` | Exit 0 | `final-check-4.log` |
| `python3 -m unittest discover -s tests -v` | Exit 0; 273 tests, OK with one skip | `final-check-5.log` |
| `git diff --check origin/main...HEAD` | Exit 0 | `final-check-6.log` |
| `git diff --check` | Exit 0 | `final-check-7.log` |
| `git diff --cached --check` | Exit 0 | `final-check-8.log` |

Round 3 return: F1's implementation and local regression/mutation verification
are complete. Only `validators/routing_resolution.py`,
`tests/test_routing_resolution.py` and this contract changed, all within
section 4. W1 remains outside the permitted paragraph scope. No new file,
dependency, network, push, PR, other checkout or delegated agent was used.
There is no active HOLD. TC-0009.2 re-review and contract acceptance remain
with the orchestrator; this fix round writes no independent-critique verdict.
No additional Learn Back proposal was introduced by this bounded fix.

### TC-0009.2 independent critique: orchestrator record

Source: the orchestrator's critique record supplied in this session.
Usage metrics, dispatch identifiers and launch commands were not supplied.
The provenance below records their absence rather than reconstructing them.

TC-0009.2 round 1: radiant-verifier, deep, claude-opus-5-5-high,
no verdict (third-party quota), usage metric not supplied, harness agy-claude,
dispatch identifier not supplied.

The `agy-claude:deep` review hit a third-party quota mid-review and returned
no verdict. The checkout was left unchanged.

TC-0009.2 round 2: radiant-verifier, deep, gemini-4-neon-high,
FAIL, usage metric not supplied, harness agy, dispatch identifier not supplied.

The critique ran on head `137ad87` with `authors: codex`. Blocking F1:
`resolve()` failed open on single-pass authors iterables in
`validators/routing_resolution.py`. Non-blocking W1:
`docs/routing.md:87-88` still documents `resolve` without `authors=()`;
that paragraph was left unchanged as outside section 4.

TC-0009.2 round 3: radiant-verifier, deep, gemini-4-neon-high,
PASS, usage metric not supplied, harness agy, dispatch identifier not supplied.

After TC-0009.1 round 3 (`79a801c`, `02ec609`), the same critic re-reviewed
head `02ec6097f0044bffa73ee4d9958eaf67c5c4c5cf`, with `authors: codex`.
Verdict: `PASS`. F1 is resolved. W1 carries forward as non-blocking. The
checkout remained at `02ec609`, clean. This recording leaves section 12's
acceptance checkboxes unchanged.

### Tecbot readback of the docs-only delta after PASS

- **Who:** Tecbot readback
- **Date:** 2026-12-05 America/Sao_Paulo
- **Range read back:** `02ec6097f0044bffa73ee4d9958eaf67c5c4c5cf..1078b3ee5a8fe752f16e3ed53850271611d4bbab`
- **Commands used:** `git diff 02ec609..HEAD --stat` and the full `git diff 02ec609..HEAD`
- **Commits in the range:**
  - `9e4db9f19ada7c6d9bee94e184c1bedd95add79f` `docs(contract): record tc-0009 independent critique results`
  - `1078b3ee5a8fe752f16e3ed53850271611d4bbab` `docs(routing): document authors param and superseded plan rule`
- **Files changed:** only `docs/plans/TC-0009-cross-vendor-verification.md` and `docs/routing.md`
- **Stat:** `2 files changed, 46 insertions, 7 deletions`
- **Scope check:** no path outside `docs/` changed; no code, tests, validators, or adapters changed.
- **Commit notes:**
  - `9e4db9f` adds the orchestrator record of TC-0009.2 rounds 1-3 (`agy-claude` quota with no verdict; `agy` `gemini-4-neon-high` FAIL on F1 at `137ad87`; same critic PASS at `02ec609`). It does not change behavior.
  - `1078b3e` updates the reference-library `resolve()` signature and return-path wording to include `authors=()`, and marks the 2026-11-24 Plans and Task Contracts second-opinion bullet as superseded by the 2026-12-04 `plan-second-opinion` update.
- **Verdict:** the delta is docs-only. The recorded PASS at `02ec609` is not invalidated by this delta. No code or tests changed after the PASS head.

# 17. Completion rule

> **Do not declare DONE because the code looks right. Declare DONE only when the observable criteria, the applicable engineering and the verification evidence converge.**

# 18. Owner decisions

Source of entries 1 to 6: Rafael's answers of 2026-12-04 at 17:46 BRT
(America/Sao_Paulo), approved by Rafael via the Coo decision card and
relayed to the planning session with his words quoted verbatim: "Q1: A"
"Q2: A" "Q3: A" "Q4: A" "Q5: A" "Q6: A". Each chooses option (A), the
recommended option of its question below, so the contract impact of each
entry is the chosen option as the question states it. These answers do not
authorize the Build and do not activate the contract; Build authorization
and activation are recorded separately when the owner gives them.

1. **`2026-12-04`:** Where the constraint is enforced: option (A), a refusal
   at resolution. "Q1: A". **Contract impact:** section 5 "The independent
   rule and resolution": a schema 2 rule marked `independent: true` makes
   `resolve` skip candidates sharing a vendor with any author, return
   `HOLD` when none remains, and refuse without authors; no static
   `independent_of` check is added.
2. **`2026-12-04`:** Where the vendor fact lives: option (A), a required
   `vendor` key in each adapter's `provides.json`, an opaque kebab-case
   token compared only by equality. "Q2: A". **Contract impact:** section 5
   "The vendor fact"; the five declarations and `validate_provides` in
   section 4; a missing key fails the repository check.
3. **`2026-12-04`:** Whether the plan second opinion is a routing rule:
   option (A), a new independent rule `plan-second-opinion` plus the card;
   `second-opinion` stays for large reads. "Q3: A". **Contract impact:**
   section 5 "The routing example" and its golden rows; criterion 4 of
   sections 11 and 12.
4. **`2026-12-04`:** Whether the critique rule gains a fallback: option
   (A), `agy` as the second candidate of the `critique` profile after
   `agy-claude`, and a `when` covering any Build, recorded as a dated
   paragraph in `routing.md`. "Q4: A". **Contract impact:** section 5 "The
   routing example", its table and "Documentation".
5. **`2026-12-04`:** What happens when no model from a different vendor is
   available: option (A), Rafael may approve, for one contract, a model
   critique from an author's vendor, recorded in that contract's section 18
   with the reason; the orchestrator never dispatches a same-vendor critic
   on its own and takes a resolver `HOLD` or a runtime dispatch failure to
   Rafael. "Q5: A". **Contract impact:** section 5 "The practice card" (the
   exception and exception-path sentences) and "The owner-approved
   exception" (approval before dispatch, direct dispatch of the named
   harness outside `resolve`, the `owner-exception:` marker, verification),
   their content test in section 11, sections 12 and 13.
6. **`2026-12-04`:** When the living pages are updated: option (A), tracked
   upkeep right after merge: with Prod's approval per lab planning, the
   orchestrator (Tecbot) opens a tracking issue in `faelplg/design-systems`
   and updates the pages through a PR there; the contract reaches `DONE` at
   Build acceptance and is not held open. "Q6: A". **Contract impact:**
   section 5 "Post-merge upkeep", sections 4 and 6.

### Questions as asked

The questions and options stay as the record of what was asked; the chosen
option of each is marked, and its answer follows it.

1. **Where the constraint is enforced: a refusal at resolution, or a check
   that flags a rule.** Issue #64 accepts either ("Routing cannot resolve a
   verifier from the writer's vendor, or a check flags it").
   - (A) **Chosen on 2026-12-04.** Refusal at resolution: a schema 2 rule marked `independent: true`
     makes `resolve` skip candidates that share a vendor with any author
     the orchestrator passes, `HOLD` when none remains, and refuse to
     resolve without authors. Changes: `resolve` gains `authors`; the
     operator must know who wrote the work, which provenance already
     records; it covers escalations, such as a bug fix that moved from
     `codex` to `claude-code`, because the authors are the real ones.
   - (B) A static check: a rule names the rule it critiques
     (`independent_of: build`), and the validator flags a candidate sharing
     a vendor with any candidate of that rule. Changes: no resolver
     argument and the repository check catches it before dispatch, for
     every declared candidate, fallbacks included; but it checks declared
     routes, not the work that ran, so an undeclared runtime escalation,
     such as the bug-fix switch the owner routing leaves to the
     orchestrator's judgment, slips past; and each Build rule needs its own
     critique rule.
   - (C) Both. Changes: the cost of both and two keys to keep consistent,
     for little gain over (A), since the example is checked by tests at
     resolution anyway.
   - Recommendation: (A). The author of a critique is known only at
     dispatch; a static pairing would miss the undeclared escalation case
     of section 2.
   - **Answer:** option (A), "Q1: A", answered on 2026-12-04 at 17:46 BRT, approved by Rafael via the Coo decision card.
2. **Where the vendor fact lives.**
   - (A) **Chosen on 2026-12-04.** A required `vendor` key in each adapter's `provides.json`, an
     opaque kebab-case token compared only by equality. Changes: five
     declaration files, `validate_provides` and its tests; Demerzel's
     reader ignores the key (section 3); a new adapter declares it like
     `cli`.
   - (B) The same key, optional: an adapter without it is treated as an
     unknown vendor, which an independent rule skips. Changes: older or
     third-party adapters keep validating, but a missing fact silently
     removes a candidate instead of failing at the repository check.
   - (C) A `vendors` map in the user's `routing.json`. Changes: no adapter
     change, but a fact about the adapter's models moves to user
     configuration, outside what TC-0005 made the adapters own, and each
     machine could declare it differently.
   - Recommendation: (A). It keeps one fact in one adapter file, the
     property ADR-0004 set, and a missing fact fails loudly.
   - **Answer:** option (A), "Q2: A", answered on 2026-12-04 at 17:46 BRT, approved by Rafael via the Coo decision card.
3. **Whether the plan second opinion is a routing rule or only a practice.**
   - (A) **Chosen on 2026-12-04.** A rule and the practice: a new independent rule
     `plan-second-opinion` resolves to the `wide-reading` profile, and
     `second-opinion` stays for large reads, which have no author. Changes:
     one more example rule and golden rows; a plan written on `claude-code`
     gets `agy`, and one written on `agy` gets `HOLD`.
   - (B) Mark the existing `second-opinion` rule `independent`. Changes: no
     new rule, but every large read must then pass authors, though it
     critiques nothing.
   - (C) Only the practice card covers plans; no routing rule changes.
     Changes: smallest diff, but nothing checks the second opinion, which
     issue #64 names next to the Build.
   - Recommendation: (A). It checks the plan second opinion as issue #64
     asks, without forcing authors on reads.
   - **Answer:** option (A), "Q3: A", answered on 2026-12-04 at 17:46 BRT, approved by Rafael via the Coo decision card.
4. **Whether the example's critique rule gains a fallback for authors its
   only candidate cannot serve.** Today it routes only to `agy-claude`, so
   with the refusal of question 1 (A) the critique of a `claude-code` Build
   (the `frontend` rule) or of an `agy-claude` author resolves to `HOLD`.
   - (A) **Chosen on 2026-12-04.** Add `agy` as a second candidate of the `critique` profile and make
     the rule's `when` cover any Build. Changes: every author set of one
     vendor gets a critic; the golden table of section 5 holds; this adds a
     route the 2026-11-24 owner routing did not name, recorded as a dated
     paragraph in `routing.md`.
   - (B) Keep `agy-claude` alone and keep "Critique of a Codex Build".
     Changes: the owner's routing stays as set; a `claude-code` Build's
     critique holds until the owner adds a route, and the golden rows for
     those authors become `HOLD`.
   - (C) Add `agy`, then `codex`, so even two-vendor authors get a third
     vendor. Changes: `codex` becomes a critic route, which the owner
     routing has not used for critique.
   - Recommendation: (A). It lets the example route a critique for every
     Build rule it defines, while keeping `agy-claude` first for Codex
     Builds as the owner chose.
   - **Answer:** option (A), "Q4: A", answered on 2026-12-04 at 17:46 BRT, approved by Rafael via the Coo decision card.
5. **What happens when no model from a different vendor is available.**
   This happens in two distinct ways. A resolver `HOLD`: the rule declares
   no viable candidate from a vendor other than the authors', so `resolve`
   returns `HOLD` with its reasons; the resolver has no quota or
   availability input and never holds for those. A runtime dispatch
   failure: resolution selected a candidate of another vendor, but its
   harness fails to run it, for example on quota exhaustion, as the
   TC-0008 probes saw (`RESOURCE_EXHAUSTED (code 429)`), or an outage.
   Deterministic checks and a human critic are not in question here: the
   card lists them as independence that involves no model critique. In
   every option the orchestrator does not dispatch a same-vendor critic
   and does not change a route on its own; it takes either case to Rafael,
   with the resolver's reasons or the dispatch error. The options differ
   in what Rafael may choose.
   - (A) **Chosen on 2026-12-04.** Rafael may approve, for one contract, a model critique from an
     author's vendor, recorded in that contract's section 18 with the
     reason; the card states this owner-approved exception, and the
     Completion report records it as a limitation. Other choices stay
     open: a human critique, waiting for the other vendor, or a new route.
     Changes: a quota outage does not block acceptance without Rafael's
     word; each exception is visible in its contract.
   - (B) Never a same-vendor model critique: Rafael chooses a human
     critique, waits for the other vendor, or adds a route; the card states
     no exception. Changes: the strictest reading of the card; a contract
     whose risk needs a model critique waits when the other vendor is
     unavailable.
   - (C) The orchestrator falls back to a same-vendor model critique on its
     own and records the limitation. Changes: no wait; the rule becomes
     advisory exactly when it binds, and no owner word backs the exception.
   - Recommendation: (A). It keeps the exception with Rafael, case by case,
     and on the record, while Article VIII asks for independence "when that
     increases confidence", a judgment the owner makes.
   - **Answer:** option (A), "Q5: A", answered on 2026-12-04 at 17:46 BRT, approved by Rafael via the Coo decision card.
6. **When the living pages are updated.** `AGENTS.md` says: "When you
   change the Constitution, the thesis, a skill, an adapter, a template or
   an ADR, update the affected page"; their source is in
   `faelplg/design-systems`, outside this repository and the Build's reach.
   This contract changes a skill, five adapter declarations and adds an
   ADR. In every option the contract reaches `DONE` at Build acceptance, as
   [delivery flow section 7](../delivery-flow.md#7-contract-done) requires
   before the PR and merge stages; the page update is post-merge upkeep
   tracked outside the contract and never holds it open.
   - (A) **Chosen on 2026-12-04.** Tracked upkeep right after merge: after the Build PR merges, and
     with Prod's approval per lab planning, the orchestrator (Tecbot) opens
     a tracking issue in `faelplg/design-systems`, added to `lab.fael.tech`,
     and updates the map, glossary and use case pages through a PR there
     that cites it. Changes: the pages follow `AGENTS.md` with only the
     merge-to-upkeep gap; the step is visible on the board; the contract
     and the Build are unaffected.
   - (B) A follow-up issue only: after the Build PR merges, with Prod's
     approval, the orchestrator opens the tracking issue, and lab planning
     schedules it like any other item, with no commitment here on when.
     Changes: departs from `AGENTS.md`'s timing by Rafael's decision,
     recorded here; the pages may lag for longer.
   - (C) A parallel PR before the Build PR merges, with Prod's approval.
     Changes: the pages match at merge time, but they may describe text
     that review then changes, and the parallel PR must follow every fix
     round.
   - Recommendation: (A). It meets `AGENTS.md` as closely as the
     cross-repository boundary allows, keeps the contract's `DONE` where
     delivery flow puts it, and describes only merged text.
   - **Answer:** option (A), "Q6: A", answered on 2026-12-04 at 17:46 BRT, approved by Rafael via the Coo decision card.
