# Radiant Task Contract - Radiant - Demerzel synergy / single source of harness facts

**Contract ID:** `TC-0005`\
**Template version:** `0.4`\
**Project:** `radiant`\
**Iteration:** `Demerzel synergy milestone, issue #35`\
**Status:** `DONE` - accepted by Rafael on 2026-12-03 at 09:59 BRT: "Aceito" ("Accepted."); PR #77, merge `638cd576e4e3d2ed8af2951ba8e2fcb8bb33f62e`\
**Owner:** `Fael (human); Build by an authorized agent`\
**Risk tier:** `2` - the change reaches `validators/check_dispatch.py`, the dispatch gate Demerzel calls through its pin, the routing format every user's `routing.json` follows, and `check_repository.py`, the CI gate of every Radiant change\
**Capability:** `default`\
**Engineering Baseline:** `Radiant Engineering Baseline v0.1`\
**Engineering Profile:** `none`\
**Entry commit:** `ee7f40d044e1910e3b90a249ced25695be96b4a1`; the planning baseline is `4e4ff16d43ea83c589b3557cea99227029f7769a`\
**Tracking:** [issue #35](https://github.com/faelplg/radiant/issues/35), sub-issue of epic [#30](https://github.com/faelplg/radiant/issues/30); related [#29](https://github.com/faelplg/radiant/issues/29) (open), [#63](https://github.com/faelplg/radiant/issues/63) (closed by PR #75), [#64](https://github.com/faelplg/radiant/issues/64) (open, out of scope) and [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60) (the consumer follow-up)

Routing: the Build runs as `radiant-dev` at `standard`, the build tier, on
the Codex harness. The independent critique runs as `radiant-verifier` at
`deep`, on a model from a vendor different from the Build's, as section 11
defines. Model IDs go only in the provenance lines of the Completion report,
as [radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance)
requires.

Activation: the owner authorized the Build on 2026-12-03 at 00:25 BRT:
"Pode fazer o build." ("You may run the Build."). The Demerzel compatibility
probe uses commit `67215da9f0b0c5b1beca1451f161872ff7d62645`. Before
activation, the orchestrator confirmed the owner's `routing.json` present
at its default path.


### Clarification 2026-12-03: historical schema 1 fixture (confirmed)

During the Build, the Build raised HOLD on a contract inconsistency: section
11 requires `tests/fixtures/routing-schema1.json` to preserve the planning
baseline byte for byte, including model IDs in historical `why` text,
while the model-ID scan did not exclude it. The orchestrator recommended
option 1 - keep the fixture unchanged and exempt it as historical test
evidence in sections 7, 11 and 12 - and the owner confirmed it on
2026-12-03 as decision 8 of section 18. Both baseline byte comparisons
remain required, and the fixture stays immutable. This confirms the scope
of owner decision 4 rather than departing from it. Entries 1 to 7 of
section 18 are unchanged.

## 1. Objective

> **Each adapter's `capabilities.json` and `provides.json` are the only place in Radiant that holds harness kinds, models and efforts; the routing format separates policy (unit type to capability and constraints) from resolution (to harness, model and effort); `docs/routing.example.json` validates in the new schema; and resolving the rules of `docs/routing.example.json`, which represent the `codex` and `claude-code` routes of the 2026-11-24 owner routing in `docs/routing.md`, gives the same harness, capability, model, effort and approval as at the planning baseline, as a golden table test shows for schema 1 and schema 2. The `agy` routes of that owner routing stay outside the table until #29 lands.**

## 2. Why this task exists

**Source plan/spec:**

- [Issue #35](https://github.com/faelplg/radiant/issues/35): goal, scope,
  out of scope and acceptance. The verifier-vendor rule lives only in
  [#64](https://github.com/faelplg/radiant/issues/64); Demerzel gets a note
  here and its change in
  [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60).
- [Issue #63](https://github.com/faelplg/radiant/issues/63), closed by PR #75:
  "#35 requires the same result as today, so today's routing has to be
  current first". [docs/routing.md](../routing.md#owner-routing-2026-11-24)
  and [the example](../routing.example.json) at the planning baseline are
  that "today".
- [Issue #29](https://github.com/faelplg/radiant/issues/29): the `agy`
  adapter has not landed; only `adapters/codex` and `adapters/claude-code`
  exist. Its 2026-11-24 comment records the `agy` assignments.
- [ADR-0002](../adrs/ADR-0002-backend-dispatch-demerzel.md), section
  "Routing rules format": the schema 1 format this contract evolves.
- [radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance):
  "Model IDs appear only in these reports and in the adapters."

**Hypothesis or risk reduced:**

- Today a harness fact changes in several places: a new effort level or a
  new harness touches Demerzel code, `adapters/render_bootstrap.py` and the
  docs, and a model rename touches `docs/routing.md` as well as the adapter
  (it happened on 2026-11-24). A routing rule also mixes "what this unit
  type needs" with "how this machine serves it", so a rule such as front end
  carries `capability: deep` only to reach one harness's larger model.
  Moving the facts into the adapter files and splitting the format makes
  each change land in one file, and lets `agy` arrive as adapter files.
- What would refute it: the split cannot reproduce today's resolution for
  every rule of the example and every unit floor, or keeping Demerzel working requires changing
  the shape of `capabilities.json` or of the `check_dispatch.py routing`
  output. The Build then stops on HOLD instead of changing the expected
  table or a consumer's reader.

## 3. Inputs

The agent may assume as input:

- the documents in section 2, [routing](../routing.md),
  [integration](../integration.md#demerzel-boundary),
  [the validators README](../../validators/README.md) and
  [verification](../verification.md);
- `adapters/*/capabilities.json`, `adapters/*/provides.json`,
  `adapters/render_bootstrap.py`, `validators/check_dispatch.py`,
  `validators/dispatch_formats.py`, `validators/check_repository.py` and
  their tests, as the code, output and test style to follow;
- the planning baseline's `docs/routing.example.json`, the schema 1 file
  that the golden table describes (section 11);
- Demerzel, read-only, at the commit the activation records. Planning read
  the `main` working tree at `67215da9f0b0c5b1beca1451f161872ff7d62645`;
  Demerzel's `.radiant.json` pins Radiant at
  `93d61c0e1f39025e55cc10049cc82c9854c04434`. By owner decision 7, the
  Build reads Demerzel only with `git -C <checkout> show <commit>:<path>`,
  and the request supplies the checkout's absolute root; the contract does
  not carry it, because the repository check refuses personal paths.

The owner's `routing.json` is not an input of the Build: it lives in the
owner's dotfiles and #35 does not change it. Planning did not read its
content. Section 11 has the orchestrator, not the Build, check it read-only.

Do not infer missing inputs that would materially change the solution.

### Inventory of duplicated harness facts

Line references are to the planning baseline for Radiant and to the Demerzel
commit above.

| # | Fact | Where it is today | Problem | Fate in this contract |
| --- | --- | --- | --- | --- |
| 1 | Which harnesses exist | `adapters/render_bootstrap.py:9-14` (keys of `ADAPTERS`) and `:73` (`--adapter` choices); `validators/check_dispatch.py:20,46-47` (a directory with three files); `validators/check_repository.py:74,91,98` (any directory); Demerzel `src/herdr/backend.ts:16` (keys of `KIND`) and `:104` | Three Radiant definitions of "an adapter", two of them different, and a Python list next to them | One discovery function in `validators/adapter_facts.py`; `render_bootstrap.py` uses it; Demerzel note |
| 2 | Harness CLI, the herdr launch kind | Demerzel `src/herdr/backend.ts:16` (`claude-code` to `claude`, `codex` to `codex`); ADR-0002 lines 51-55 list herdr kinds as history | Radiant does not hold it, so a consumer must | `provides.json` gains `cli` |
| 3 | Accepted effort levels | Demerzel `src/herdr/backend.ts:17-20`; Radiant accepts any non-empty text, `validators/dispatch_formats.py:172-174`; `docs/routing.md:28-29` describes dropping an unaccepted one | Radiant cannot say whether an effort is valid | `provides.json` gains `efforts` |
| 4 | Subagent rendering per harness | `adapters/render_bootstrap.py:10-13` (agent template, extension, read-only line) | A new adapter needs a Python edit | `provides.json` gains `subagents` |
| 5 | Model per capability | Source: `adapters/codex/capabilities.json:2-4`, `adapters/claude-code/capabilities.json:2-4`. Copies: `docs/routing.md:56-74` (adapter model IDs, the `agy` model IDs at `:61-64,72-74`, and the prose at `:65-70` that restates both maps); `docs/routing.example.json:8,14` (model IDs in `why`). Historical evidence, not a copy: `docs/adrs/ADR-0001-delegation-roles.md:369` | Each model rename edits docs too; the delegation skill keeps model IDs in adapters and reports | `capabilities.json` unchanged and read-only; the copies are removed by owner decision 4; ADR-0001 stays read-only |
| 6 | Policy mixed with resolution | `docs/routing.example.json:4-36` (every rule's `use` names harness, capability and effort); `:19` (`capability: deep` only to reach the larger model, explained at `docs/routing.md:65-68`); format at `docs/routing.md:32-50`; validator at `validators/dispatch_formats.py:152-208` | A machine fact is restated in every rule that needs it | Schema 2, section 5 |
| 7 | The resolution algorithm | Described at `docs/routing.md:16-30`; implemented only in Demerzel `src/radiant/route.ts:23-64` | Radiant cannot test "same result as today" | A reference resolver in Radiant, used by the golden test |

Compatibility constraints, not duplicates, that the design keeps:

- Demerzel `src/radiant/catalog.ts:44-45` refuses a `capabilities.json`
  whose values are not all strings; `:46-47` reads only `provides` from
  `provides.json` and ignores other keys; `src/radiant/route.ts:56` reads
  `models[capability]`.
- Demerzel `src/radiant/validators.ts:144-169` reads the stdout of
  `check_dispatch.py routing` as `{rules: [{id, use, approval}], default}`
  with candidates `{harness, capability, effort}`, and `:28` matches the
  message text `harness without an adapter`.

## 4. Allowed scope

### Paths allowed to change

```text
adapters/codex/provides.json
adapters/claude-code/provides.json
adapters/codex/README.md
adapters/claude-code/README.md
adapters/render_bootstrap.py
validators/adapter_facts.py
validators/routing_resolution.py
validators/dispatch_formats.py
validators/check_dispatch.py
validators/check_repository.py
validators/README.md
tests/test_adapter_facts.py
tests/test_routing_resolution.py
tests/fixtures/routing-schema1.json
tests/test_dispatch_formats.py
tests/test_check_dispatch.py
tests/test_repository.py
tests/test_integration.py
docs/routing.md
docs/routing.example.json
docs/integration.md
docs/verification.md
docs/adrs/ADR-0004-routing-policy-and-resolution.md
docs/adrs/ADR-0002-backend-dispatch-demerzel.md
docs/plans/TC-0005-single-source-harness-facts.md
```

`validators/adapter_facts.py`, `validators/routing_resolution.py`,
`tests/test_adapter_facts.py`, `tests/test_routing_resolution.py` and
`tests/fixtures/routing-schema1.json` are new. The module is not named
`adapters.py`: when `validators/` is not on `sys.path`, `import adapters`
would silently load the top-level `adapters/` directory as a namespace
package instead of failing. The two ADR paths follow owner decision 6:
`ADR-0002` takes only its `Partly superseded by` header line, as it did for
ADR-0003. Adapter READMEs,
`docs/integration.md` and `docs/verification.md` take pointer sentences only.
In `tests/test_integration.py`, existing tests change only where they read
the adapter list.

### Paths read-only

```text
adapters/*/capabilities.json
adapters/*/agent.template.*
adapters/global.template.md
constitution/
skills/
templates/
engineering/
validators/check_project.py
validators/check_contract.py
validators/task_contracts.py
validators/practice_cards.py
validators/radiant_yaml.py
docs/adrs/ADR-0001-delegation-roles.md
docs/adrs/ADR-0003-demerzel-independent-core.md
docs/history/
docs/plans/ (every file except this contract)
README.md
docs/capabilities.md
the Demerzel checkout of section 3
the owner's routing.json
```

`adapters/global.template.md` stays read-only: the standing decisions of
section 5 keep its adapter line hand-written.

### External systems allowed

- None for the Build. GitHub, through `gh`, only for the orchestrator to open
  this contract's PR after the owner authorizes it.

### Network

`DENIED` except the authorized push and PR.

### Execution units

```yaml radiant-units
units:
  - id: TC-0005.1
    role: radiant-dev
    requires: []
    objective: Move harness facts into each adapter provides.json and read adapters through one discovery module.
    writes: [adapters/codex/provides.json, adapters/claude-code/provides.json, adapters/render_bootstrap.py, validators/adapter_facts.py, validators/dispatch_formats.py, validators/check_dispatch.py, validators/check_repository.py, tests/test_adapter_facts.py, tests/test_dispatch_formats.py, tests/test_repository.py, tests/test_integration.py]
    depends_on: []
    done_when: The suite passes, rendered subagents match the entry commit byte for byte, and a fixture adapter passes every check with no code change.
  - id: TC-0005.2
    role: radiant-dev
    requires: []
    objective: Add routing schema 2 with policy separate from resolution, the fold and the reference resolver, and migrate the example.
    writes: [validators/dispatch_formats.py, validators/routing_resolution.py, validators/check_dispatch.py, validators/check_repository.py, docs/routing.example.json, tests/test_routing_resolution.py, tests/fixtures/routing-schema1.json, tests/test_dispatch_formats.py, tests/test_check_dispatch.py, tests/test_repository.py]
    depends_on: [TC-0005.1]
    done_when: The golden table test passes for schema 1 and schema 2, and schema 1 output is byte for byte the entry commit output.
  - id: TC-0005.3
    role: radiant-dev
    requires: []
    objective: Document the facts, the two schemas, the migration path and the note for Demerzel.
    writes: [docs/routing.md, docs/integration.md, docs/verification.md, validators/README.md, adapters/codex/README.md, adapters/claude-code/README.md, docs/adrs/ADR-0004-routing-policy-and-resolution.md, docs/adrs/ADR-0002-backend-dispatch-demerzel.md, docs/plans/TC-0005-single-source-harness-facts.md]
    depends_on: [TC-0005.2]
    done_when: The repository check passes and every inventory row of section 3 has its fate in the diff.
```

The units run in order; each depends on the one before, so their shared
paths do not overlap in time.

## 5. Required outputs

1. `adapters/<harness>/provides.json`, for both adapters: the harness facts
   of the data shape below, with `provides` unchanged.
2. `validators/adapter_facts.py`: the one adapter discovery and fact reader
   that `check_dispatch.py`, `check_repository.py` and `render_bootstrap.py`
   use, with tests in `tests/test_adapter_facts.py`.
3. `validators/dispatch_formats.py`: `validate_provides` for the new keys,
   and `validate_routing` for schema 1, unchanged, and schema 2.
4. `validators/routing_resolution.py`: `fold`, from schema 2 to the
   schema 1 shape, and `resolve`, the reference implementation of the
   algorithm in `docs/routing.md`, with the golden table test in
   `tests/test_routing_resolution.py` and its baseline in
   `tests/fixtures/routing-schema1.json`.
5. `validators/check_dispatch.py`: `routing` accepts both schemas; for
   schema 2 it prints the folded schema 1 shape (owner decision 1).
6. `docs/routing.example.json` in schema 2.
7. Docs: `docs/routing.md` (facts, both schemas, how they are applied,
   migration), the Demerzel note in `docs/integration.md`,
   `validators/README.md`, pointers in the adapter READMEs and
   `docs/verification.md`, and ADR-0004 (owner decision 6).

Do not create additional artifacts without an observed need.

### Data shape: adapter facts

`capabilities.json` keeps its shape and values: exactly `deep`, `standard`
and `light`, each mapped to one full model ID. It stays the only place for
models, and Demerzel's `catalog.ts:44-45` and `render_bootstrap.py` keep
reading it unchanged.

`provides.json` gains three required keys, as the standing decisions below
record:

| Key | Rule |
| --- | --- |
| `provides` | Unchanged: requirement terms from `requirements.json` |
| `cli` | Non-empty text without whitespace: the command that starts the harness, which is also the herdr launch kind |
| `efforts` | List of unique, non-empty effort levels the harness CLI accepts, from lowest to highest; may be empty when the harness has no effort control |
| `subagents` | `null` when Radiant renders no subagents for the harness; otherwise `{template, extension, read_access}`: a template file in the adapter's directory, an extension starting with `.`, and the text a read-only profile gets |

For the two adapters, values move from where they are today, with no new
fact:

```json
{
  "provides": [],
  "cli": "codex",
  "efforts": ["minimal", "low", "medium", "high", "xhigh"],
  "subagents": {
    "template": "agent.template.toml",
    "extension": ".toml",
    "read_access": "sandbox_mode = \"read-only\"\n"
  }
}
```

```json
{
  "provides": [],
  "cli": "claude",
  "efforts": ["low", "medium", "high", "xhigh", "max"],
  "subagents": {
    "template": "agent.template.md",
    "extension": ".md",
    "read_access": "tools: Read, Grep, Glob, WebFetch, WebSearch\n"
  }
}
```

`cli` and `efforts` come from Demerzel `src/herdr/backend.ts:16-20`, whose
comment says they are "only effort levels already checked on the installed
CLI"; `subagents` comes from `adapters/render_bootstrap.py:10-13`.

An adapter is a directory in `adapters/` with `README.md`,
`capabilities.json` and `provides.json`, as `check_dispatch.py:44-47` already
says; `check_repository.py` keeps reporting a directory that misses one of
them, as its current tests require.

### Data shape: routing schema 2

```json
{
  "schema": 2,
  "policy": {
    "rules": [
      { "id": "build", "when": "Standard implementation and Build units",
        "resolve": "implementation", "why": "Owner routing (2026-11-24): Codex at medium effort" },
      { "id": "bug-fix", "when": "Bug investigation and fix units",
        "resolve": "investigation",
        "why": "High effort first; after 2 failures the orchestrator may escalate effort or switch harness (retry policy, not expressed by the static fallback list)" },
      { "id": "frontend", "when": "Front-end interface units",
        "resolve": "interface", "why": "Claude Code at medium effort on its deep model" },
      { "id": "plans-and-contracts", "when": "Planning and non-docs Task Contracts",
        "capability": "deep", "resolve": "judgment",
        "why": "Second opinion uses agy once its adapter exists" },
      { "id": "independent-critique", "when": "Critique of a Codex Build",
        "capability": "deep", "approval": "human", "resolve": "judgment",
        "why": "Stand-in until the agy adapter can serve this rule" }
    ],
    "default": "implementation"
  },
  "resolution": {
    "implementation": [{ "harness": "codex", "effort": "medium" }],
    "investigation": [{ "harness": "codex", "effort": "high" }],
    "interface": [{ "harness": "claude-code", "capability": "deep", "effort": "medium" }],
    "judgment": [{ "harness": "claude-code", "effort": "high" }]
  }
}
```

The `why` texts above follow owner decision 4; each `id` and `when` is the
planning baseline's, so the golden table compares them.

`resolution` is keyed by named profiles (`implementation`, `investigation`,
`interface`, `judgment`), not by capability tier, which departs from the
issue's shorthand "resolution (capability to harness, model, effort)". The
baseline needs it: at floor `deep`, `build` resolves to `codex` at `medium`
and `plans-and-contracts` to `claude-code` at `high`, so one capability
leads to two harnesses and two efforts, and `build` and `bug-fix` share
harness and capability but not effort. A map keyed by capability would
change those rows of the golden table (section 11). Each profile still ends
in a capability, the rule's or the candidate's own, and the model still
comes from the adapter's `capabilities.json` for it, so the issue's chain
from capability to harness, model and effort holds inside every profile.

| Field | Rule |
| --- | --- |
| `schema` | `1` or `2`; any other value is refused |
| `policy` | Exactly `rules` and `default` |
| `policy.rules[]` | Exactly the keys `id`, `when`, `resolve` and the optional `capability`, `approval` and `why`; `id`, `when`, `approval` and `why` keep their schema 1 rules |
| `policy.rules[].capability` | Optional: the capability this unit type resolves at, used by every candidate of its resolution that has no capability of its own. A policy constraint: "plans need judgment" |
| `policy.rules[].resolve`, `policy.default` | The name of an entry in `resolution` |
| `resolution` | Kebab-case names to non-empty candidate lists; every entry is referenced by a rule or by `default` |
| candidate | Exactly the schema 1 keys `harness`, `capability` and `effort`. A candidate's `capability` is harness-specific resolution, such as front end on `claude-code`, and is never below the `capability` of a rule that references the entry. An `effort` outside the adapter's `efforts` is refused (owner decision 2) |

Model IDs stay out of both schemas; the model comes from the adapter's
`capabilities.json` for the resolved capability.

`fold` turns schema 2 into the schema 1 shape: each policy rule becomes
`{id, when, use, approval?, why?}`, where `use` is its resolution's
candidate list and each candidate without `capability` takes the rule's
`capability` when the rule has one; `default` becomes its resolution's list.
The fold loses nothing that resolution uses, so one resolver serves both
schemas, and the folded view is the `routing` output for schema 2 (owner
decision 1).

`resolve(view, rule_id or none, floor, requires, adapters)` follows
`docs/routing.md:16-30` and, in Demerzel, the candidate walk of
`src/radiant/route.ts:23-64`, the effort check of
`src/herdr/backend.ts:225-235` and the rule lookup and approval of
`src/radiant/dispatch.ts:96-98,120-122`: walk the rule's
candidates, or `default` without a rule; skip a harness without an adapter,
one whose `provides` does not cover `requires` and one whose capability,
the candidate's or else the floor, is below the floor; the first viable
candidate gives `{harness, capability, model, effort, approval}`, where
`model` is the adapter's `capabilities.json` value. For a schema 1 file, an
effort outside the adapter's `efforts` is returned as omitted with its
reason, as Demerzel's `prepare` omits today an effort its list lacks; by
owner decision 2, validation refuses such a schema 2 file before `resolve`. Without a viable
candidate it returns `HOLD` with one reason per candidate. An unknown rule
id is an error, not `default`. Choosing the rule stays orchestrator
judgment, as today.

### Backward compatibility and migration

- **Schema 1 keeps validating and resolving.** `check_dispatch.py routing`
  on a schema 1 file prints the same bytes as at the entry commit, and
  `resolve` gives the golden table for it. No existing `routing.json`
  breaks, including the owner's, which stays on schema 1 until the owner's
  dotfiles migrate it in their own change, outside this contract, as #29
  also leaves it.
- **Demerzel at its current pin**
  (`93d61c0e1f39025e55cc10049cc82c9854c04434`) sees nothing until it bumps
  the pin ([no silent update](../integration.md#no-silent-update)).
- **Demerzel after a pin bump, before #60.** `capabilities.json` keeps its
  shape, so `catalog.ts:44-45` reads it; `catalog.ts:46-47` ignores the new
  `provides.json` keys; by owner decision 1, `check_dispatch.py routing`
  prints the schema 1 shape for either schema, so `validators.ts:144-169`
  reads it and `route.ts` resolves as before; the message
  `harness without an adapter` keeps its text.
- **AIKM and other consumers** reach Radiant through the pin,
  `check_project.py` and the opt-in `check_contract.py`; neither changes.
  Planning did not inspect AIKM.
- **Migration path:** (1) this contract lands with both schemas;
  (2) faelplg/demerzel#60 reads `cli` and `efforts` and bumps its pin;
  (3) the owner's dotfiles move `routing.json` to schema 2, following the
  per-rule mapping `docs/routing.md` gains: each schema 1 rule becomes a
  policy rule with the same `id`, `when`, `approval` and `why`, whose
  `resolve` names an entry holding its `use` list; (4) by owner decision 5,
  schema 1 has no end date, and removing it is a later owner decision in its
  own issue, after Demerzel and the dotfiles migrate.

### Adding an adapter, and checking it without `agy`

With this design, adding a harness whose CLI serves one model per Radiant
capability needs only its directory: `README.md`, `capabilities.json`,
`provides.json` and, when `subagents` is not `null`, its agent template. No
validator, resolver, renderer, schema or test changes. Two limits remain,
stated rather than hidden: the navigation pointers that already name each
adapter (the global block, which `check_repository.py:73-76` checks,
`README.md` and `docs/capabilities.md`) get one line each; and a harness
that needs more than one model per capability, which `agy` may, is left to
#29 by the standing decisions below.

Without an `agy` adapter, a test proves the property on a fixture: in an
isolated copy of the tree, as `tests/test_repository.py` builds, it adds
`adapters/fixture-harness/` with the three files and a template, plus the
global block line, and shows that `check_repository.py` passes,
`check_dispatch.py routing` accepts schema 1 and schema 2 files naming it,
`resolve` returns its model and effort, and `render_bootstrap.py --adapter
fixture-harness --agents-dir <temporary directory>` writes its subagents,
with no file outside `adapters/fixture-harness/` and that one line changed.
With the fixture's `subagents` set to `null`, `check_repository.py` still
passes and `render_bootstrap.py --adapter fixture-harness` is refused as an
invalid choice.

### Note for Demerzel

The follow-up is [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60),
in its own repository and session; this Build changes no Demerzel file. The
note, which `docs/integration.md` points to from the Demerzel boundary, says
what Radiant now offers:

- `src/herdr/backend.ts:16` (`KIND`) can read `cli` and
  `src/herdr/backend.ts:17-20` (`EFFORT`) can read `efforts` from
  `adapters/<harness>/provides.json` of the pinned checkout, and the harness
  list can come from the adapters it finds.
- Launch mechanics stay Demerzel's: the flags in `modelArgs`
  (`src/herdr/backend.ts:237-245`), the per-harness branch of `launch()`
  (`:332-368`) and the Claude Code worktree hook (`:233`, `:375`) are
  backend code, not harness facts. A harness listed by Radiant without
  launch code in the backend is refused with a message that names it.
- `src/radiant/route.ts:23-64`, with the effort check at
  `src/herdr/backend.ts:225-235`, repeats the resolution algorithm; by owner
  decision 3, Radiant's resolver is a library function only, so `route.ts`
  stays, and a command is decided with #60.

### Standing decisions

These are the author's proposals where issue #35, a non-goal or the
baseline already settles the choice. They are not owner decisions and do not
go into section 18; each stands unless the owner overturns it in review.

| Decision | Choice | Basis |
| --- | --- | --- |
| Where the new harness facts live | In `provides.json`, as the data shape above shows, not in a new `adapters/<harness>/harness.json`; `provides.json` then holds more than requirement terms, and Demerzel's current reader ignores the new keys | Issue #35 scope: "Adapter `capabilities.json` and `provides.json` become the only place"; a third file is one the issue did not name |
| More than one model per capability, which `agy` may need | Not in this contract; until #29 settles `agy`'s facts on the CLI, the "adapter files only" property holds for harnesses that serve one model per capability | Section 6 non-goal: no `agy` fact (#29); designing the shape now would precede the facts it serves |
| The adapter list in the global bootstrap block | Kept as the hand-written line that `check_repository.py:73-76` already checks; a new adapter adds one line there | Section 6 non-goal and section 14: the rendered global block must not change, and rendering the list from adapter facts would change it |
| Keys of `resolution` | Named profiles, not capability tiers | The paragraph under "Data shape: routing schema 2" and the golden table of section 11 |

### Questions for the owner

Each question is a plain choice; option (A) is the recommended one. The
owner answered all seven on 2026-12-01, choosing (A) each time; the answers
are in [section 18](#18-owner-decisions). The questions and both options
stay here as the record of what was decided.

1. **What `check_dispatch.py routing` prints for schema 2.**
   - (A) The folded schema 1 shape, `{"schema": 2, "rules": [...], "default": [...]}`.
     Consequence: Demerzel dispatches a schema 2 file with no code change;
     the success output is a derived view, not the parsed file, and the
     docstring and README say so.
   - (B) The parsed schema 2 value. Consequence: the output stays "the
     parsed value"; Demerzel refuses schema 2 files with `validator-failed`,
     which points at `python3` or the Radiant checkout, until #60 adapts.
   - Answered 2026-12-01: (A), section 18.
2. **An effort the adapter does not list, in schema 2.**
   - (A) Refused by validation, naming the rule, harness and effort.
     Consequence: a typo fails before dispatch; a CLI that gains an effort
     level waits for the adapter update. Schema 1 keeps accepting any
     non-empty effort.
   - (B) Accepted, and `resolve` omits it with a reason, as schema 1 does.
     Consequence: one behavior for both schemas; mistakes surface only at
     dispatch.
   - Answered 2026-12-01: (A), section 18.
3. **How the reference resolver is exposed.**
   - (A) As a library function used by the tests only. Consequence: the
     golden table is checkable now; Demerzel keeps `route.ts`; a command is
     decided with #60.
   - (B) Also as `check_dispatch.py resolve <rule|-> --capability <c> [--requires <term>...] [rules]`.
     Consequence: #60 can drop its copy of the algorithm; one more public
     command and output to keep stable.
   - Answered 2026-12-01: (A), section 18.
4. **Model IDs outside the adapters.**
   - (A) `docs/routing.md` and the example name no model ID: the owner
     routing section names harness, capability tier and effort, points to
     the adapters for models, and points to #29's 2026-11-24 comment for the
     `agy` assignments until that adapter lands. Consequence: a model rename
     touches only the adapter; the dated section is rewritten in place.
   - (B) The "Owner routing (2026-11-24)" section, merged in PR #75, stays
     as written. Consequence: the owner's record stays word for word; the
     model IDs there stay a copy to update by hand.
   - Answered 2026-12-01: (A), section 18.
5. **How long schema 1 is accepted.**
   - (A) With no end date; removing it needs a later owner decision and its
     own issue, after Demerzel and the dotfiles move. Consequence: nothing
     breaks; two readers stay in the validator.
   - (B) Deprecated now, with removal planned before the v1.0.0 tag
     ([#54](https://github.com/faelplg/radiant/issues/54)). Consequence: a
     date to plan by; the owner's `routing.json` must move first.
   - Answered 2026-12-01: (A), section 18.
6. **ADR.**
   - (A) A new ADR-0004 records the policy and resolution split and the
     harness facts, and partly supersedes ADR-0002's "Routing rules format";
     ADR-0002 gets only its `Partly superseded by` header line. Consequence:
     the structural decision lives where `AGENTS.md` says structural
     decisions live.
   - (B) No ADR; `docs/routing.md` and this contract record it.
     Consequence: one document fewer; ADR-0002 keeps describing schema 1
     only.
   - Answered 2026-12-01: (A), section 18.
7. **Demerzel compatibility probe.**
   - (A) The Build reads, read-only, `src/radiant/catalog.ts`,
     `src/radiant/validators.ts`, `src/radiant/route.ts`,
     `src/radiant/dispatch.ts` and `src/herdr/backend.ts` at the Demerzel
     commit recorded at activation, confirms the line references of
     sections 3 and 5, and reports in section 16. Consequence: the
     compatibility tests mirror the real readers; the sandbox needs read
     access to that checkout.
   - (B) No probe; the compatibility tests mirror the references as planned.
     Consequence: no consumer access; a drift in Demerzel since planning is
     found at its pin bump.
   - Answered 2026-12-01: (A), section 18.

### Build order

Each step is one commit; after each, every automated check of section 11
passes. New files are staged before the full test run:
`tests/test_repository.py` copies only `git ls-files` into its fixtures.

1. **Adapter facts, test-first (TC-0005.1).** Tests for discovery, the new
   `provides.json` rules, render output and the fixture adapter; see them
   fail; implement; see them pass. Commit:
   `refactor(adapters): hold harness facts in provides.json`.
2. **Schema 2 and the golden table, test-first (TC-0005.2).** Add the
   baseline fixture first and the golden test against schema 1, which
   fails only because `routing_resolution.py` does not exist; then schema 2
   validation, fold and resolver, whose effort tests follow owner decision 2
   (omission in `resolve` for schema 1; refusal in schema 2 validation);
   then migrate the example. Commit:
   `refactor(routing): separate policy from resolution in schema 2`.
3. **Docs (TC-0005.3).** Commit:
   `docs(routing): document harness facts and routing schema 2`.

## 6. Non-goals

This task must **not**:

- add or check the rule that the verifier's vendor differs from the
  author's, or any vendor constraint; that is #64;
- add the `agy` adapter or any `agy` fact (#29);
- change any file in Demerzel, AIKM or another consumer, or the owner's
  `routing.json` or dotfiles;
- change any `capabilities.json` value or shape, any agent template or the
  subagents and global block that `render_bootstrap.py` produces;
- change `check_project.py`, `check_contract.py` or their output;
- add policy constraints other than `capability` and `approval`, such as
  `requires` per rule;
- add a schema 1 to schema 2 conversion command;
- update the living pages in `faelplg/design-systems`; `AGENTS.md` asks for
  that after an adapter or ADR change, so the orchestrator tracks it as a
  follow-up issue.

Finding an improvement outside this scope does not authorize implementing it.

Record it as an observation or a Learn Back candidate.

# 7. Functional requirements

- [x] `validators/adapter_facts.py` lists as adapters exactly the directories of `adapters/` that hold `README.md`, `capabilities.json` and `provides.json`, and reads each one's models and facts; `check_dispatch.py`, `check_repository.py` and `render_bootstrap.py` use it, and no adapter name is written in their code.
- [x] `provides.json` without `cli`, `efforts` or `subagents`, with an unknown key, a `cli` with whitespace, a repeated or empty effort, or a `subagents` whose template is not a file of that adapter, is refused, naming the file and the key.
- [x] `render_bootstrap.py --adapter` offers the adapters whose `subagents` is not `null`, and for codex and claude-code renders files byte for byte equal to the entry commit's.
- [x] A schema 1 `routing.json` validates with the same errors as at the entry commit, and `check_dispatch.py routing` prints the same bytes for it.
- [x] A schema 2 file is refused, naming the rule or entry, for: an unknown key at any level, a `resolve` or `default` naming no entry, an unreferenced entry, a rule `capability` outside the three, a candidate capability below a referencing rule's capability, a harness without an adapter (with the text `harness without an adapter`), and an effort outside the adapter's `efforts` (owner decision 2).
- [x] `fold` of a schema 2 file gives the schema 1 shape, with the rule's `capability` on each candidate that lacks one; `fold` of the new example equals the baseline fixture in every field except `schema` and `why`.
- [x] `resolve` gives the golden table of section 11 for the baseline fixture and for the new example, for every rule and default, every floor and `requires` of `[]` and `["browser"]`; an unknown rule id is an error.
- [x] On synthetic rules, `resolve` falls back to the next candidate when the first is not viable, returns `HOLD` when every candidate's capability is below the floor, skips a harness without an adapter, and, for a schema 1 file, returns an effort outside the adapter's `efforts` as omitted with its reason; the schema 2 case is the validation refusal of the item above (owner decision 2).
- [x] `check_dispatch.py routing` on a schema 2 file prints the folded schema 1 shape, `{"schema": 2, "rules": [...], "default": [...]}` (owner decision 1).
- [x] `docs/routing.example.json` is schema 2 and passes `check_repository.py` and `check_dispatch.py routing`.
- [x] Adding the fixture adapter of section 5 needs no change outside its directory and the global block line.
- [x] After the Build, the Radiant tree outside `adapters/*/capabilities.json`, `docs/plans/`, `docs/history/`, the historical evidence in `docs/adrs/ADR-0001-delegation-roles.md` and the immutable `tests/fixtures/routing-schema1.json` names no model ID (owner decision 4, confirmed by owner decision 8 of 2026-12-03).

# 8. Engineering Check

| Baseline                          | Status           | Application in this task | Evidence          |
| --------------------------------- | ---------------- | ------------------------ | ----------------- |
| EB-01 Deliberate complexity       | `REQUIRED`       | Three facts in an existing file, one discovery module, one schema with a fold back to the old shape; no variants, no new command unless the owner asks | Diff review against section 5 |
| EB-02 Correctness and contracts   | `REQUIRED`       | Same resolution for every rule, floor and requirement set; schema 1 output byte for byte; Demerzel's readers keep their inputs | Golden table test; byte comparison in section 11 |
| EB-03 Verification and tests      | `REQUIRED`       | Test-first, failing-before evidence, mutation proof of every new rule and of the golden test | Commands in section 11 |
| EB-04 Security and privacy        | `REQUIRED`       | Validators stay read-only; a `subagents.template` never leaves its adapter directory; the owner's file is read only by the orchestrator | Tests with `../` and absolute template paths; readback |
| EB-05 Maintainability             | `REQUIRED`       | Each fact in one file; resolution in one function; no adapter name in code | `rg` for adapter names in `validators/` and `adapters/render_bootstrap.py`; review |
| EB-06 Dependencies                | `REQUIRED`       | Standard library only | Diff review |
| EB-07 Diagnosis                   | `REQUIRED`       | Every refusal names the file, rule or entry and the key; HOLD lists one reason per candidate | Assertions on message text |
| EB-08 Experience and efficiency   | `APPLICABLE`     | A user migrates a schema 1 file from the mapping in `docs/routing.md` alone | Readback of the migration section against the baseline fixture |

### Practices

| Practice | Serves | Why it applies here | Evidence |
| --- | --- | --- | --- |
| `tdd` | EB-03 | The golden table is known before any code moves | Failing runs before each implementation, in the Completion report |
| `test-strategy` | EB-03 | Rules are unit tested; the gates are proven at their CLI boundary in an isolated tree | `tests/test_adapter_facts.py`, `tests/test_routing_resolution.py`, `tests/test_check_dispatch.py`, `tests/test_repository.py` |
| `solid-ocp` | EB-05 | A new harness extends Radiant through data, not code | The fixture adapter test |
| `adr` | EB-01 | The routing format of ADR-0002 changes | ADR-0004, by owner decision 6 |

# 9. Project-specific constraints

Taken from `AGENTS.md` and the earlier contracts:

- Python 3.9+, standard library only; no `match`, no `X | Y` types.
- English, plain hyphen, no em or en dash, no horizontal dividers in new text.
- Validators stay read-only.
- No absolute personal path in any Markdown file; the repository check
  refuses them.
- Model IDs only in the adapters and in reports; tests read models from the
  adapters, as `tests/test_integration.py` already does.

# 10. Dependency policy

### New runtime dependency allowed?

`NO`

# 11. Verification plan

## Automated

```text
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py
python3 -m unittest discover -s tests -v
python3 validators/check_contract.py docs/plans/TC-0005-single-source-harness-facts.md
python3 validators/check_dispatch.py units docs/plans/TC-0005-single-source-harness-facts.md
python3 validators/check_dispatch.py routing docs/routing.example.json
git diff --check
git diff --cached --check
```

## Golden table

The baseline is `tests/fixtures/routing-schema1.json`, a byte copy of the
planning baseline's example:
`git show 4e4ff16d43ea83c589b3557cea99227029f7769a:docs/routing.example.json | cmp - tests/fixtures/routing-schema1.json`
exits 0. If the example changes on `main` before activation, the Build stops
on HOLD. In the model column, `codex:deep` means the `deep` value of
`adapters/codex/capabilities.json`, which the test reads from the file and
never writes as an ID.

With `requires` `[]`:

| Rule | Floor | Harness | Capability | Model | Effort | Approval |
| --- | --- | --- | --- | --- | --- | --- |
| `build` | `deep` | `codex` | `deep` | `codex:deep` | `medium` | none |
| `build` | `standard` | `codex` | `standard` | `codex:standard` | `medium` | none |
| `build` | `light` | `codex` | `light` | `codex:light` | `medium` | none |
| `bug-fix` | `deep` | `codex` | `deep` | `codex:deep` | `high` | none |
| `bug-fix` | `standard` | `codex` | `standard` | `codex:standard` | `high` | none |
| `bug-fix` | `light` | `codex` | `light` | `codex:light` | `high` | none |
| `frontend` | `deep` | `claude-code` | `deep` | `claude-code:deep` | `medium` | none |
| `frontend` | `standard` | `claude-code` | `deep` | `claude-code:deep` | `medium` | none |
| `frontend` | `light` | `claude-code` | `deep` | `claude-code:deep` | `medium` | none |
| `plans-and-contracts` | `deep` | `claude-code` | `deep` | `claude-code:deep` | `high` | none |
| `plans-and-contracts` | `standard` | `claude-code` | `deep` | `claude-code:deep` | `high` | none |
| `plans-and-contracts` | `light` | `claude-code` | `deep` | `claude-code:deep` | `high` | none |
| `independent-critique` | `deep` | `claude-code` | `deep` | `claude-code:deep` | `high` | `human` |
| `independent-critique` | `standard` | `claude-code` | `deep` | `claude-code:deep` | `high` | `human` |
| `independent-critique` | `light` | `claude-code` | `deep` | `claude-code:deep` | `high` | `human` |
| default | `deep` | `codex` | `deep` | `codex:deep` | `medium` | none |
| default | `standard` | `codex` | `standard` | `codex:standard` | `medium` | none |
| default | `light` | `codex` | `light` | `codex:light` | `medium` | none |

With `requires` `["browser"]`, every row above is `HOLD`, with the reason
that the adapter's `provides` does not cover `browser`. An unknown rule id
is an error.

Limitation: the table covers only the rules of the baseline example, the
`codex` and `claude-code` routes of the 2026-11-24 owner routing. Its `agy`
routes (docs-only work, large refactors, the plans second opinion and
critique through `agy`) are in neither fixture and stay uncovered until #29
lands. Until then, a routing rule naming `agy` keeps failing validation as
at the planning baseline: a schema 1 file whose rule `docs-only` has the
candidates `agy` then `codex` exits 1 with
`{"errors": ["rule 'docs-only': harness without an adapter 'agy'"]}`, the
`codex` fallback notwithstanding, and a test in
`tests/test_check_dispatch.py` asserts those bytes, plus the text
`harness without an adapter` for a schema 2 entry naming `agy`.

The test asserts the table for `resolve(baseline fixture)`, for
`resolve(fold(docs/routing.example.json))` and for the parsed stdout of
`check_dispatch.py routing` on each of the two files, which prints the
folded view for schema 2 (owner decision 1). The plans and critique rows at `standard`
and `light` need the new rule-level `capability`; the front end rows need
the candidate's own `capability`; the build and default rows at `deep` show
that a single "capability to harness" map would have changed today's
result, which is why `resolution` has named profiles (section 5).

Every rule of the table has one candidate, so the table alone cannot prove
fallback or the skips. Synthetic rules in `tests/test_routing_resolution.py`
cover what section 7 lists: a first candidate whose harness has no adapter,
then a viable one, resolves to the second; a candidate whose own capability
is below the floor is skipped, and a rule whose every candidate is below the
floor is `HOLD` with one reason per candidate; an effort outside the
adapter's `efforts` resolves with the effort omitted and its reason in
schema 1; in schema 2 the test is that validation refuses it (owner
decision 2).

## Focused verification

- Every item of section 7 has a test. Format tests run on data; command and
  repository tests run the real command in a temporary directory, as
  `tests/test_check_dispatch.py` and `tests/test_repository.py` do.
- Failing-before: each new test is run before its implementation and seen
  to fail, and the Completion report shows each run. Tests of new modules
  fail with `ModuleNotFoundError`, which proves only that they reach the new
  code; each rule's own proof is its mutation below. Tests of existing files
  fail on the missing behavior while every existing test passes.
- Mutation proof, after each commit and one change at a time: drop the
  rule capability in `fold`; ignore the candidate capability in `resolve`;
  let a candidate below the floor win; stop at the first candidate instead
  of falling back; skip the `provides` check; return an unaccepted effort
  as applied in `resolve` (schema 1); accept an effort outside `efforts`
  in schema 2 validation; return `default` for an unknown rule; drop `why` from
  the `routing` output of a schema 1 file; discover adapters with
  `is_dir()` only; hard-code the render table again; accept a template path
  outside the adapter. Commit before mutating; see the named test fail;
  restore with `git checkout -- <file>`; see the suite pass; gate each step
  on the exit code. The report names the test each mutation broke.
- Byte comparisons, saved at the entry commit and at the end and compared
  with `cmp`: `check_dispatch.py routing tests/fixtures/routing-schema1.json`
  against the entry commit's `check_dispatch.py routing docs/routing.example.json`;
  `check_dispatch.py units templates/task-contract.md`; and
  `render_bootstrap.py`, its `--adapter codex` and `--adapter claude-code`
  outputs, compared with `diff -r`.
- Demerzel compatibility, in `tests/test_adapter_facts.py` and
  `tests/test_check_dispatch.py`: every `capabilities.json` value is a
  string; `provides.json` keeps `provides` as a list of strings; the
  `routing` output for both schemas has `rules` with `id`, `use` and
  optional `approval`, and candidates with only `harness`, `capability` and
  `effort`. By owner decision 7, the Build confirms these against the
  recorded Demerzel commit.
- The orchestrator, not the Build, confirms before activation that the
  owner's file exists at its default path, then runs
  `python3 validators/check_dispatch.py routing` with no argument, on that
  file, at the entry commit and at the end, and compares the two exit codes
  and, with `cmp`, the two stdouts; the Build never opens the file.
- `rg` over `validators/` and `adapters/render_bootstrap.py` finds no
  adapter name in code. By owner decisions 4 and 8, `rg` over the tree,
  outside `adapters/*/capabilities.json`, `docs/plans/`, `docs/history/`,
  `docs/adrs/ADR-0001-delegation-roles.md` and
  `tests/fixtures/routing-schema1.json`, finds no model ID from the adapters.
  The ADR evidence and the byte-exact fixture are historical and read-only;
  the fixture exclusion is confirmed by owner decision 8 of 2026-12-03.
  Tests otherwise read model IDs from the maps.

## Readback

After execution:

- reopen each changed file, both `provides.json`, the example, every error
  message and the migration section of `docs/routing.md`;
- confirm that no path outside the Allowed scope changed, against the entry
  commit, including committed, staged, unstaged and untracked changes
  (`git diff --name-only <entry>..HEAD` and `git status --porcelain`).

## Independent critique

`REQUIRED`

- `radiant-verifier` at `deep`, independent of the author as
  [Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence)
  requires: neither the Build session nor the session that wrote this
  contract. Following the 2026-11-24 owner routing, it runs on a model from
  a vendor different from the Build's, through `agy` or, while that has no
  adapter, through `claude-code`; this is a routing choice, not a rule this
  contract adds ([delivery flow](../delivery-flow.md#5-independent-critique)).
  It checks the result against this contract, issue #35's acceptance and
  section 18, and re-derives at least the `frontend`, `plans-and-contracts`
  and `build` at `deep` rows of the golden table by hand.
- Launched and collected by the orchestrator, never by the Build. The
  orchestrator records role, capability, harness, full model ID and command
  in the Completion report's provenance.
- External prerequisites: the chosen harness installed and authenticated on
  the owner's machine.

# 12. Acceptance criteria

The task can only be declared `DONE` when:

- [x] `python3 validators/check_dispatch.py routing docs/routing.example.json` exits 0 on the schema 2 example, and `check_repository.py` passes (issue #35);
- [x] `python3 -m unittest discover -s tests -p test_routing_resolution.py` passes, asserting every row of the golden table for the schema 1 baseline and the schema 2 example (issue #35);
- [x] `cmp` shows that `check_dispatch.py routing` on the baseline fixture prints the same bytes as the entry commit on its example, and that rendered subagents and the global block are unchanged;
- [x] `rg` finds no adapter name in `validators/` code or `adapters/render_bootstrap.py`, and no file outside `adapters/*/provides.json` holds the facts of `cli`, `efforts` and `subagents` as data: `rg` over `validators/` and `adapters/render_bootstrap.py` finds no launch command table, effort list, agent template name, extension or read-only line, and no doc outside `docs/plans/` and `docs/history/` restates an adapter's effort list; a routing rule's `effort` uses a level and does not count (issue #35);
- [x] the fixture adapter test passes with no change outside its directory and the global block line;
- [x] a routing rule naming `agy` fails validation as at the planning baseline, as section 11 states, and the Completion report records that the `agy` routes of the 2026-11-24 owner routing are not covered until #29 lands;
- [x] `git diff --name-only <entry>..HEAD` shows no `adapters/*/capabilities.json` change and no file outside the Allowed scope;
- [x] `docs/integration.md` has the note for Demerzel, linking faelplg/demerzel#60 (issue #35);
- [x] the owner's `routing.json` was confirmed present before activation, and the orchestrator's before and after runs on it exit with the same code and print the same bytes;
- [x] all applicable checks in section 11 pass;
- [x] there was no change outside the Allowed scope;
- [x] relevant limitations are recorded;
- [x] the final evidence was read, not just presumed from the exit code.
- [x] the model-ID scan finds no adapter model ID outside `adapters/*/capabilities.json`, `docs/plans/`, `docs/history/`, the historical evidence in `docs/adrs/ADR-0001-delegation-roles.md` and the immutable `tests/fixtures/routing-schema1.json`, per owner decision 8 of 2026-12-03; both fixture byte comparisons still pass.

All acceptance criteria are checked. Final owner acceptance was granted by
Rafael on 2026-12-03 at 09:59 BRT ("Aceito" / "Accepted.") following Build PR #77
and merge `638cd576e4e3d2ed8af2951ba8e2fcb8bb33f62e`.

# 13. HOLD conditions

Stop and ask for a decision when:

- the Build would need to depart from an owner decision of section 18;
- the golden table cannot hold for schema 1 or schema 2 without changing a
  row, or the baseline example changed on `main` since planning;
- keeping Demerzel working needs a change to `capabilities.json`'s shape,
  to the `routing` output beyond the folded schema 2 view of owner
  decision 1, or to any Demerzel file;
- a fact needs a value that no current source holds, such as an effort level
  not in Demerzel's checked lists;
- the design needs a vendor rule (#64), an `agy` fact (#29) or a change to
  the owner's `routing.json`;
- the agent would need to write outside the authorized paths;
- the minimal solution no longer fits the contract.

`HOLD` is a valid result.

# 14. FAIL conditions

Mark `FAIL` when:

- acceptance criteria cannot be met;
- resolution of any golden row changes;
- schema 1 output, rendered subagents or the global block change;
- verification shows a material regression in the existing checks;
- an external blocker makes the goal impossible within this contract.

Do not disguise `FAIL` as `DONE WITH NOTES`.

# 15. Change budget

The agent may:

- refactor adapter discovery in `check_dispatch.py`, `check_repository.py`
  and `render_bootstrap.py` into `validators/adapter_facts.py`;
- update directly affected tests and pointers.

The agent may not, without HOLD:

- change `capabilities.json`, an agent template or the global block;
- add commands, schema keys or output fields that section 5 and the owner's
  answers do not name;
- refactor validators beyond the routing and adapter code.

# 16. Completion report

### Status

`DONE`. The owner (Rafael) accepted TC-0005 on 2026-12-03 at 09:59 BRT in the
words "Aceito" ("Accepted."), closing the contract after Build
[PR #77](https://github.com/faelplg/radiant/pull/77) merged at
`638cd576e4e3d2ed8af2951ba8e2fcb8bb33f62e` (closing issue #35).

Earlier Build history: the Build returned `DONE` with contract status `VERIFY`
on 2026-12-03 (the [template](../../templates/task-contract.md) includes
`VERIFY`, not `REVIEW`). Unit .1 and .2 critiques were reported by the
orchestrator, and the owner confirmed the fixture exemption on 2026-12-03
(decision 8 of section 18). Part B resumed after the orchestrator's 2026-12-03
option 1 clarification resolved HOLD. The fixture stays byte-identical. No
network, push, PR, issue creation, branch switch, consumer edit, pin bump or
owner-routing read was performed during the Build. No active-contract pointer
exists in this repository, so none needs clearing.

### Changed

Line references in the implementation rows refer to the indicated commits;
the docs row refers to the files delivered with this report.

| Commit or increment | Paths and evidence |
| --- | --- |
| `ec27c9f` activation | This contract:7 and :25: authorization, entry revision, fixed Demerzel probe revision and orchestrator's owner-file presence confirmation |
| `59c4290` unit .1 | `validators/adapter_facts.py:14`: discovery; :30: model/fact reader; `validators/dispatch_formats.py:24`: declaration rules; `adapters/render_bootstrap.py:40`: rendering from facts; both `adapters/*/provides.json:1`; `tests/test_adapter_facts.py:15`, `tests/test_repository.py:191`: fact and fixture checks |
| `058499a` unit .1 critique fixes | `validators/adapter_facts.py:39`: relative labels; `validators/dispatch_formats.py:31`: checks only for present values; `tests/test_integration.py:320`: null-adapter filtering; `adapters/render_bootstrap.py:90`: duplicate root removed; regression tests in the allowed test files |
| `b52070c` unit .2 | `validators/routing_resolution.py:12`: fold; :31: reference resolve; `validators/dispatch_formats.py:263`: schema 2 rules; `validators/check_dispatch.py:44`: folded output; `validators/check_repository.py:80`: shared facts for routing; `docs/routing.example.json:1`; schema 1 fixture and golden, command, format and repository tests |
| `065df2c` unit .2 critique nits | `validators/dispatch_formats.py:336`: effort diagnostics; `validators/check_dispatch.py:46`: schema-specific discovery; `tests/test_routing_resolution.py:139`: absent effort has no omission reason; format regressions |
| Unit .3, this docs commit | `docs/routing.md:1`: facts, both schemas, fold, migration and consumer note; `docs/integration.md:262`: Demerzel follow-up pointer; `validators/README.md:15`: shared reader/reference library and output protocol; adapter READMEs and `docs/verification.md`: pointers only; ADR-0004; ADR-0002:8 supersession pointer only; this contract's evidence and confirmed fixture decision |

Inventory rows 1 to 7 have these outcomes:

| Row | Fate in the delivery |
| --- | --- |
| 1, adapter list | Shared discovery/fact module used by gates and renderer; fixture extension and incomplete-directory tests; hand-written navigation retained |
| 2, CLI | `cli` in each declaration; guide and Demerzel #60 note explain consumer adoption |
| 3, efforts | `efforts` in each declaration; schema 2 validates against them; schema 1 omission behavior retained; docs point to the lists |
| 4, subagents | Template, extension and read-access text moved into `subagents`; renderer uses them and output bytes are unchanged |
| 5, models | Capability maps unchanged; current model copies removed from guide/example; immutable historical fixture explicitly exempted from scans |
| 6, mixed policy/resolution | Schema 2 example, validator and fold; schema 1 kept; migration guide and ADR-0004 explain the split |
| 7, resolution | Reference library and golden/synthetic tests; consumer algorithm and launch mechanics left in Demerzel, with #60 as follow-up |

### Verification evidence

Commands below were run at the repository root with Python 3.14; the code
uses Python 3.9+ APIs and no new runtime dependency. This Build did not run a
separate Python 3.9 interpreter. Detailed commands, full output, exit codes,
failing-before runs and mutation logs were retained in ephemeral local
session logs. The reproducible gates and results are recorded inline below.

| Verification | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py` | Exit 0; document/link/anchor and repository checks pass |
| `python3 -m unittest discover -s tests -v` | Exit 0; 206 tests, OK |
| `python3 validators/check_contract.py docs/plans/TC-0005-single-source-harness-facts.md` | Exit 0; template 0.4; tdd, test-strategy, solid-ocp, adr |
| `python3 validators/check_dispatch.py units docs/plans/TC-0005-single-source-harness-facts.md` | Exit 0; three execution units unchanged |
| `python3 validators/check_dispatch.py routing docs/routing.example.json` | Exit 0; schema 2 marker with rules/use/default derived view |
| `python3 -m unittest discover -s tests -p test_routing_resolution.py -v` | Exit 0; 17 tests, OK |
| `git diff --check` and `git diff --cached --check` | Exit 0; no whitespace errors |
| Planning-baseline example against `tests/fixtures/routing-schema1.json`, using `git show` and `cmp` | Exit 0; exact bytes preserved |
| Schema 1 fixture's routing stdout against entry example stdout, using `cmp` | Exit 0; exact output bytes preserved |
| Global block, both subagent sets and units-template stdout against supplied entry artifacts and an independent reconstruction from `git archive` | Every cmp/diff exits 0; both render revisions use the same root for absolute pointers; current CLI outputs also compared |
| Model-ID `rg` with the section 11 exclusions, including the clarified historical fixture exception | Exit 1; no matches |
| Adapter-name/fact-table `rg` over `validators/` and `adapters/render_bootstrap.py` | Exit 1; no matches for adapter names, launch tables, effort lists, templates, extensions or read-only lines |
| Effort-list scan of Markdown outside plans/history | Exit 1; no copied adapter effort lists; individual routing requests remain valid uses |
| Entry-to-delivery changed paths, plus staged/unstaged/untracked status | Only section 4 paths; capability maps, templates and consumer files unchanged |

Golden evidence covers every rule and default at all three floors, with
`requires: []` and `requires: [browser]`, for four views: schema 1 fixture,
folded schema 2 example and each command's parsed stdout. These are 144
row/scenario assertions: 72 selections and 72 HOLD results. Tests read model
IDs from the adapters. Fold equality checks every field except schema and
`why`. The `agy` schema 1 command asserts the exact refusal bytes from
section 11, despite the fallback; schema 2 keeps the consumer's error phrase.

Failing-before evidence:

| Round | Observed before implementation |
| --- | --- |
| Unit .1 | Discovery import failed with ModuleNotFoundError; format tests reported 36 TypeErrors for the absent adapter-directory argument; fixture/repository tests had seven assertion failures. These API failures alone do not prove each rule; mutations below do |
| Unit .1 critique fixes | Relative-label tests failed for both files; missing-key diagnostic tests had eight assertion failures; the null-adapter integration regression failed before filtering. An initial fixture-delimiter failure was corrected before reproducing that loop's failure |
| Unit .2 | The schema 1 golden test first failed only because routing_resolution was absent. Schema 2 format tests then had 34 assertion failures, command tests two and fixture test one. After implementation, three migration assertions failed until the example migrated |
| Unit .2 critique nits | Empty/whitespace efforts produced three duplicate-diagnostic failures; an unreferenced profile produced one empty-owner-label failure. The new omitted-effort assertion already passed because it protects existing behavior |
| Unit .3 | Documentation delivery; no new runtime behavior or test-first code increment |

Mutation proofs ran after their commits, one change at a time. Each killed
mutation produced assertion failure, exit 1; each restoration used
`git checkout -- <file>`, exit 0, followed by a passing full suite. The full
suite grew from 166 to 170, then 203 and finally 206 tests. There were 19
killed initial unit .1 mutations, 26 unit .1 critique-fix proofs, nine unit .2
proofs and three unit .2 nit proofs. Each mutation is mapped below; reused
format refusals in the 26-proof round use the same named format tests.

| Mutation or group | Test that failed |
| --- | --- |
| Directory-only discovery | `test_adapter_facts.AdapterFactsTests.test_discovery_requires_all_three_files` |
| Hard-coded render table | `test_repository.FixtureAdapterTests.test_fixture_passes_repository_routing_and_rendering` |
| Outside template, missing template file, absolute template inside adapter | `test_dispatch_formats.ProvidesTests.test_template_must_be_a_file_within_adapter` |
| Skip declaration validation | `test_adapter_facts.AdapterFactsTests.test_reader_names_file_and_invalid_key` |
| Missing or unknown declaration key | `test_dispatch_formats.ProvidesTests.test_missing_and_unknown_keys_fail` |
| Invalid provides type, unknown or repeated requirement | `test_dispatch_formats.ProvidesTests.test_provides_refusals` |
| Invalid CLI | `test_dispatch_formats.ProvidesTests.test_cli_refusals` |
| Invalid or repeated efforts | `test_dispatch_formats.ProvidesTests.test_efforts_refusals` |
| Invalid subagent type, accepted missing key, unknown key, invalid template type, extension or read-access type | `test_dispatch_formats.ProvidesTests.test_subagents_shape_refusals` |
| Absolute model or provides error labels | `test_repository.RepositoryCheckTests.test_broken_adapter_files_use_relative_posix_labels` |
| Passing null adapter to renderer choices | `test_repository.FixtureAdapterTests.test_global_block_integration_supports_null_subagents` |
| Duplicate missing provides, cli or efforts diagnostics | `test_dispatch_formats.ProvidesTests.test_missing_keys_report_only_the_missing_key` |
| Duplicate missing template, extension or read-access diagnostics | `test_dispatch_formats.ProvidesTests.test_missing_subagent_keys_report_only_the_missing_key` |
| Drop inherited rule capability | `test_routing_resolution.ResolutionTests.test_fold_inherits_rule_capability_and_preserves_candidate_override` |
| Ignore candidate capability; skip provides | `test_routing_resolution.GoldenTableTests.test_schema1_golden_table` |
| Below-floor candidate wins | `test_routing_resolution.ResolutionTests.test_all_candidates_below_floor_hold_with_each_reason` |
| Stop instead of trying fallback | `test_routing_resolution.ResolutionTests.test_fallback_skips_missing_adapter` |
| Apply unaccepted schema 1 effort | `test_routing_resolution.ResolutionTests.test_schema1_unaccepted_effort_is_omitted_with_reason` |
| Accept unlisted schema 2 effort | `test_dispatch_formats.RoutingSchema2Tests.test_schema2_effort_outside_adapter_list_is_refused` |
| Default for unknown rule | `test_routing_resolution.ResolutionTests.test_unknown_rule_is_an_error_not_default` |
| Drop schema 1 why | `test_check_dispatch.RoutingCommandTests.test_schema1_output_preserves_why_and_exact_bytes` |
| Duplicate empty-effort diagnostic | `test_dispatch_formats.RoutingSchema2Tests.test_empty_schema2_effort_has_only_the_nonempty_text_error` |
| Empty owner parentheses | `test_dispatch_formats.RoutingSchema2Tests.test_unreferenced_profile_effort_error_has_no_empty_owner_parentheses` |
| Omitted effort acquires omission reason | `test_routing_resolution.ResolutionTests.test_omitted_effort_is_none_without_an_omission_reason` |

One earlier diagnostic-only mutation survived: removing an explicit missing
subagent-key diagnostic still refused invalid input through value checks.
The semantic mutation accepting incomplete objects was then killed. No
surviving behavioral mutation is hidden by the counts above. A comparison
helper also created bytecode in `adapters/`; the repository gate refused that
incomplete directory, its newly created bytecode was removed, and the helper
was changed to execute source without creating that artifact. The restored
gate passed without weakening discovery.

Demerzel compatibility was probed only with `git show` at activation revision
`67215da9f0b0c5b1beca1451f161872ff7d62645`:

- `src/radiant/catalog.ts:44-47` reads string model values and a string-list
  `provides`, ignoring the new declaration keys.
- `src/herdr/backend.ts:16-20` supplies the migrated CLI/effort facts;
  :225-235 omits unsupported efforts; launch flags, branches and hooks remain
  consumer mechanics.
- `src/radiant/validators.ts:28,144-169` confirms the error phrase and
  rules/use/default reader shape with optional approval and candidate
  harness/capability/effort fields.
- `src/radiant/route.ts:23-64` confirms candidate walking, provides, floor and
  model lookup; `src/radiant/dispatch.ts:96-98,120-122` confirms unknown-rule
  refusal and approval handling. These probes do not demonstrate runtime
  adoption of a new pin.

The orchestrator confirmed the owner's routing file before activation and
reported that entry and after runs both exit 0. The saved entry and after
stdout artifacts, retained only as ephemeral local session evidence,
compared identical, exit 0. The Build compared only these artifacts and
never opened the owner's `routing.json`; execution of those two owner-file commands
is orchestrator-supplied evidence rather than a Build rerun.

The orchestrator reported unit .1 critique `PASS WITH FIXES`, its fixes
complete before .2, and unit .2 critique `PASS` with the three nits addressed
in `065df2c`. At Build return, final docs critique, readback and acceptance
remained with the orchestrator and owner (the fixture exemption was confirmed
on 2026-12-03 as decision 8 of section 18).

### Owner acceptance

On 2026-12-03 at 09:59 BRT, the owner (Rafael) accepted TC-0005 in the words
"Aceito" ("Accepted."). The Build PR is
[PR #77](https://github.com/faelplg/radiant/pull/77), merge commit
`638cd576e4e3d2ed8af2951ba8e2fcb8bb33f62e`, which closed issue #35. This
closure commit records the acceptance and sets the contract status to `DONE`
without inventing harness invocations or usage numbers.

### Engineering notes

- Shared facts remain in two adapter files; the extra declaration keys do
  not change the consumer's existing provides/model reader shapes. Named
  resolution profiles preserve rules that share a capability but differ in
  harness or effort. The fold preserves the consumer protocol.
- The initial model-ID exclusion contradicted the required byte-exact schema
  1 fixture. After the orchestrator recommended keeping the fixture
  unchanged and exempting it as historical evidence, the owner confirmed
  that exemption on 2026-12-03 as decision 8 of section 18: the fixture
  stays in place, unchanged and subject to both byte comparisons. This
  confirms the scope of owner decision 4 rather than departing from it.
- The Build used radiant-cycle version 0.1.6 at entry revision
  `ee7f40d044e1910e3b90a249ced25695be96b4a1` and conventional-commits. No
  dependency or unrelated validator refactor was added.

### Remaining limitations

- The golden table does not cover the `agy` routes of the 2026-11-24 owner
  routing until [#29](https://github.com/faelplg/radiant/issues/29) lands.
- `tests/fixtures/routing-schema1.json` is deliberately a historical
  snapshot (exempt from the model-ID scan per owner decision 8 of
  2026-12-03), so it contains old IDs and must not be used for live facts.
- [Demerzel #60](https://github.com/faelplg/demerzel/issues/60) must adopt
  `cli` and `efforts` and bump its pin; the owner's dotfiles migrate their
  routing in their own change. No consumer or owner-file migration occurred.
- The design-systems living-page update is tracked by the orchestrator under
  the originating [#35](https://github.com/faelplg/radiant/issues/35) work;
  no page or external repository was edited here. No separate follow-up issue
  URL was supplied to this offline Build.
- Schema 1 has no removal date. Any removal needs a later owner decision and
  its own issue after Demerzel and dotfiles migrate; creating/linking that
  issue is an orchestrator follow-up, not a removal approved by this Build.
- Final owner acceptance is complete as recorded above. Tests and source
  probes establish the recorded compatibility boundaries, not obedience in a
  new model session or consumer runtime adoption.

### Learn Back candidate

When a golden fixture must preserve historical text byte for byte, state its
historical scan exception alongside that requirement during planning. This
contract's inconsistency and resolution are concrete evidence; no shared
skill or consumer process was changed automatically.

### Provenance

The following model/effort assignments and critique outcomes are reported by
the orchestrator in the unit briefs, not independently introspected from the
runtime by this Build. Counters/durations were not supplied, so usage is
absent rather than inferred from the adapter default.

- Activation and unit .1: radiant-dev, standard, codex, `gpt-6.1-sol`, medium,
  Build returned DONE; contract then ACTIVE; usage unavailable.
- Unit .1 critique: radiant-verifier, deep, agy, `gemini-4-neon-high`
  (Gemini 4 Neon high), high, PASS WITH FIXES; usage unavailable.
- Unit .1 critique fixes: radiant-dev, standard, codex, `gpt-6.1-sol`, medium,
  DONE; fixes reported complete by the orchestrator before .2; usage unavailable.
- Unit .2: radiant-dev, standard, codex, `gpt-6.1-sol`, medium, DONE;
  usage unavailable.
- Unit .2 critique: radiant-verifier, deep, agy, `gemini-4-neon-high`
  (Gemini 4 Neon high), high, PASS with three nits; usage unavailable.
- Unit .2 nits, Part A: radiant-dev, standard, codex, `gpt-6.1-sol`, medium,
  DONE; usage unavailable.
- Unit .3 docs, Part B: radiant-dev, standard, codex, `gpt-6.1-sol`, medium,
  DONE for Build; contract VERIFY; usage unavailable.
- Orchestrator: Tecbot; dispatch, critique collection, owner-routing evidence
  and HOLD clarification reported in the briefs; final acceptance recorded on
  2026-12-03 at 09:59 BRT; runtime model, harness and usage not supplied.
- Closure acceptance: owner accepted on 2026-12-03 at 09:59 BRT ("Aceito" /
  "Accepted."); PR #77 merged at `638cd576e4e3d2ed8af2951ba8e2fcb8bb33f62e`,
  closing issue #35; contract set to `DONE`.

# 17. Completion rule

> **Do not declare DONE because the code looks right. Declare DONE only when the observable criteria, the applicable engineering and the verification evidence converge.**

# 18. Owner decisions

Source of entries 1 to 7: the owner's message in chat of 2026-12-01,
answering the seven questions of section 5. Each entry is the recommended
option (A) of the question with the same number, quoted in the owner's
Portuguese with a faithful English translation. These answers do not
authorize the Build; Build authorization and activation are recorded
separately when the owner gives them. Entry 8 records a later owner
decision of 2026-12-03.

1. **`2026-12-01`:** What `check_dispatch.py routing` prints for schema 2:
   option (A). "imprime o formato dobrado do schema 1, pra o Demerzel
   despachar schema 2 sem mudar código." ("print the folded schema 1
   format, so Demerzel can dispatch schema 2 without a code change.")
   **Contract impact:** output 5, the fold paragraph and the Demerzel
   migration bullet of section 5, the `routing` output item of section 7,
   the golden table assertion of section 11 and the `routing` output HOLD
   condition of section 13.
2. **`2026-12-01`:** An effort the adapter does not list, in schema 2:
   option (A). "a validação recusa o effort que o adapter não lista."
   ("validation refuses an effort the adapter does not list.") **Contract
   impact:** the candidate row and the `resolve` paragraph of section 5,
   build order step 2, the refusal and synthetic `resolve` items of
   section 7, and the synthetic rules and mutation list of section 11;
   schema 1 keeps accepting any non-empty effort.
3. **`2026-12-01`:** How the reference resolver is exposed: option (A).
   "resolver só como função de biblioteca, usada pelos testes." ("the
   resolver is only a library function, used by the tests.") **Contract
   impact:** output 4 adds no command, the Demerzel note of section 5 keeps
   `route.ts` in Demerzel, and section 15 refuses any `resolve` command
   without HOLD.
4. **`2026-12-01`:** Model IDs outside the adapters: option (A).
   "docs/routing.md e o exemplo não nomeiam ID de modelo; apontam pros
   adapters." ("docs/routing.md and the example name no model ID; they point
   to the adapters.") **Contract impact:** inventory row 5 of section 3, the
   `why` texts of the schema 2 example in section 5, the last item of
   section 7 and the `rg` check of section 11.
5. **`2026-12-01`:** How long schema 1 is accepted: option (A). "5A, sem
   data de fim. Remover o schema 1 fica pra uma issue própria depois que o
   Demerzel e os dotfiles migrarem." ("5A, with no end date. Removing
   schema 1 is left for its own issue after Demerzel and the dotfiles
   migrate.") **Contract impact:** step 4 of the migration path in
   section 5; the Build keeps both readers and plans no removal.
6. **`2026-12-01`:** ADR: option (A). "abre o ADR-0004 e o ADR-0002 só
   ganha a linha Partly superseded by." ("open ADR-0004, and ADR-0002 only
   gets the Partly superseded by line.") **Contract impact:** the two ADR
   paths of section 4 and unit TC-0005.3 stay, output 7 of section 5
   includes ADR-0004, and the `adr` practice of section 8 is evidenced by
   it.
7. **`2026-12-01`:** Demerzel compatibility probe: option (A). "probe só de
   leitura no Demerzel, no commit da ativação, e o resultado vai na seção
   16." ("a read-only probe of Demerzel, at the activation commit, and the
   result goes in section 16.") **Contract impact:** the Demerzel input of
   section 3 and the Demerzel compatibility check of section 11; the
   activation must record the Demerzel commit, and the Build reports the
   probe in section 16.
8. **`2026-12-03`:** Historical schema 1 fixture exemption: after a
   recommendation to keep `tests/fixtures/routing-schema1.json` where it is
   and confirm the exception, the owner answered "1. Sim." ("Yes." -
   affirming to keep `tests/fixtures/routing-schema1.json` in place and
   confirm its exemption). The fixture stays in place as a frozen byte copy
   of `4e4ff16d43ea83c589b3557cea99227029f7769a:docs/routing.example.json`
   (including the historical model IDs in two `why` lines) and is exempt as
   historical test evidence from the model-ID `rg` of sections 11 and 12,
   like `docs/adrs/ADR-0001-delegation-roles.md`; both baseline byte
   comparisons remain required. This confirms the scope of owner decision 4
   rather than departing from it. **Contract impact:** the model-ID
   exemption items of sections 7, 11 and 12, and the fixture's immutable,
   byte-compared status in section 11.
