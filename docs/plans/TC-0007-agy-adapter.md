# Radiant Task Contract - Radiant - Demerzel synergy / Antigravity CLI (agy) adapter

**Contract ID:** `TC-0007`\
**Template version:** `0.4`\
**Project:** `radiant`\
**Iteration:** `Demerzel synergy milestone, issue #29`\
**Status:** `VERIFY` - Build complete; real agy checks and round 1 critique recorded, corrections awaiting orchestrator acceptance\
**Owner:** `Fael (human); Build by an authorized agent`\
**Risk tier:** `2` - the change introduces a structural pattern (more than one adapter for one harness CLI), adds harness names that every user's `routing.json` will name, changes the global bootstrap block every harness installs and changes a route of the validated example; no validator, resolver or renderer code changes under the recommended answers\
**Capability:** `default`\
**Engineering Baseline:** `Radiant Engineering Baseline v0.1`\
**Engineering Profile:** `none`\
**Entry commit:** `51304981b39c79830995a6d9c283ebaf54a80b1f`; the planning baseline is `5c63d28878a0bf9869258946377a79a3c3820c61`\
**Tracking:** [issue #29](https://github.com/faelplg/radiant/issues/29) (milestone Demerzel synergy, due 2026-12-11) and its [2026-11-26 comment](https://github.com/faelplg/radiant/issues/29), which supersedes the model assignments of the issue body; related [TC-0005](TC-0005-single-source-harness-facts.md) and [#35](https://github.com/faelplg/radiant/issues/35) (done), [#63](https://github.com/faelplg/radiant/issues/63) and PR [#75](https://github.com/faelplg/radiant/pull/75) (the owner routing of 2026-11-24), [#64](https://github.com/faelplg/radiant/issues/64) (vendor rules, out of scope), [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60) and [faelplg/demerzel#61](https://github.com/faelplg/demerzel/issues/61) (consumer follow-ups)

Routing: the Build runs as `radiant-dev` at `standard`, the build tier, on
the Codex harness. The independent critique runs as `radiant-verifier` at
`deep`, on a model from a vendor different from the Build's, as section 11
defines. Dispatch follows ADR-0002 as corrected: the orchestrator dispatches
directly through herdr today, and through Demerzel only after
faelplg/demerzel#61. Model IDs appear only in the proposed adapter file
contents of section 5 and in the probe provenance lines of section 3, as
[radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance)
and TC-0005 allow; elsewhere this contract writes `<adapter>:<capability>`,
for example `agy:deep`, for the model an adapter maps that capability to.

Activation: the owner authorized the Build on 2026-12-03 at 15:07 BRT:
"Sim pros builds e issue." ("Yes to the builds and the issue."). All six
owner decisions and the confirmations of 2A and 5A in section 18 stand.
The entry commit is the merged main after PRs #79 and #80. Compared with
the planning baseline, only TC-0006 and this contract changed; no adapter,
example, test or validator fact source changed before activation.

## 1. Objective

> **Radiant ships `agy` adapter files whose facts come from probes of the installed `agy` CLI; a routing rule naming `agy` validates and resolves to a full `agy` model ID, with the effort expressed as the owner confirms under question 2 of section 5; the routes of the 2026-11-24 owner routing that use `agy` (docs-only work, large refactors, large reads and second opinions, and critique of a Codex Build by Claude through `agy`) have rules in `docs/routing.example.json` and rows in its golden table; and the schema 1 golden table, the 15 example rows of `build`, `bug-fix`, `frontend`, `plans-and-contracts` and the default, and every rendered subagent stay as they are at the entry commit.**

## 2. Why this task exists

**Source plan/spec:**

- [Issue #29](https://github.com/faelplg/radiant/issues/29): goal, scope,
  out of scope and acceptance. Its body names the 2026-11-17 models; the
  owner's 2026-11-26 comment is the record of the current assignments:
  Orchestrator (Neon) for large multi-file refactors, Gemini 4 Neon at high
  for large reads and second opinions, Gemini 4 Hydrogen at medium for docs
  or small tasks, and Claude through `agy` for critique of a Codex Build.
- [TC-0005](TC-0005-single-source-harness-facts.md), done: each adapter's
  `capabilities.json` and `provides.json` hold the harness facts; a harness
  "whose CLI serves one model per Radiant capability needs only its
  directory"; the shape for "more than one model per capability, which `agy`
  may need" was left to #29 by its standing decisions; and its section 11
  states that "a routing rule naming `agy` keeps failing validation" and that
  the `agy` routes "stay uncovered until #29 lands".
- [docs/routing.md](../routing.md#owner-routing-2026-11-24): the owner
  routing section and "Adding an adapter", which says "More than one model
  per capability is outside this design and belongs to #29".
- [ADR-0004](../adrs/ADR-0004-routing-policy-and-resolution.md): "Multiple
  models per capability and the `agy` adapter remain in #29".
- [radiant-cycle](../../skills/radiant-cycle/SKILL.md#plan-and-frame):
  "probe the effect of each command and flag it uses, not just their
  presence in the help text". Section 3 records those probes.

**Hypothesis or risk reduced:**

- Today the owner's `agy` routes cannot be written in `routing.json`: any
  rule naming `agy` is refused, so those units fall back to stand-ins, and
  the plan for "a Codex build is always checked by a different vendor"
  depends on `claude-code` alone. Adding the adapter as data, as TC-0005
  designed, lets those routes be validated and resolved like the others.
- What would refute it: the `agy` facts cannot be expressed in the TC-0005
  shapes without a validator, resolver, renderer or schema change, or a row
  of the schema 1 golden table or one of the 15 example rows of `build`,
  `bug-fix`, `frontend`, `plans-and-contracts` and the default changes. The
  three `independent-critique` rows of the example move to `agy-claude` by
  design (section 5). The Build then
  stops on HOLD instead of changing code or the expected table.

## 3. Inputs

The agent may assume as input:

- the documents in section 2, [routing](../routing.md),
  [integration](../integration.md), [the validators README](../../validators/README.md)
  and [verification](../verification.md);
- the two existing adapters, `adapters/render_bootstrap.py`,
  `validators/adapter_facts.py`, `validators/dispatch_formats.py`,
  `validators/routing_resolution.py`, `validators/check_dispatch.py`,
  `validators/check_repository.py` and their tests, as the shapes and test
  style to follow;
- the probe record and baseline below, as the only source of `agy` facts;
- the owner's answers to the questions of section 5, recorded in
  section 18.

The owner's `routing.json` is not an input: it lives in faelplg/dotfiles and
#29 leaves it out of scope. Planning did not read it.

Do not infer missing inputs that would materially change the solution.

### Baseline: the `agy` CLI on the owner's machine

Probed on 2026-12-03 with short non-interactive runs (`-p`, at most a few
seconds of model time each) in a scratch directory outside the repository.
`herdr --version` printed `herdr 0.9.5`, and `herdr agent start --help`
lists `agy` among the values of `--kind`. `agy usage` printed separate
quotas for "Gemini Models" and "Claude and GPT models".

| Probe | Observed effect |
| --- | --- |
| `agy --version` | `1.5.23`, exit 0. The issue body names 1.5.9 |
| `agy --help` | Flags include `--model` ("Model for the current CLI session"), `--effort` ("Reasoning effort for the current CLI session (low\|medium\|high\|xhigh\|max)"), `--mode` ("Set the agent execution mode for this session (accept-edits, auto, plan)"), `--print`/`-p`, `--output-format` (text, json, stream-json), `--print-timeout`, `--agent`, `--sandbox` and `--log-file`; subcommands include `models`, `agents` and `usage`. Exit 0 |
| `agy models` | Exit 0; 20 rows, each a model ID and a display name (provenance below). Every Gemini 4 and Claude ID ends in an effort level; the three Orchestrator IDs do not. No Flash model is listed, although the issue body names Gemini 3.8 Flash |
| `--model <listed ID>` | Runs that model; the `init` event of `--output-format stream-json` reports the ID as passed, and the `--log-file` line `Resolving model <ID>` confirms it |
| `--model <unlisted family ID> --effort <level>` | Resolves to `<family>-<level>`; the `init` event still reports the family ID as passed, so only the log shows the effective model |
| `--model <unlisted family ID>` without `--effort` | Resolves to a family default that differs by family: one Gemini 4 family resolved to its `high` ID, the Claude Sonnet family to its `medium` ID |
| `--model <listed ID> --effort <same level>` | Accepted |
| `--model <listed ID> --effort <other level>` | Exit 1: `--model <ID> conflicts with --effort=<level>` |
| `--model <family> --effort <level the family lacks>` | Exit 1: `<family> has no "<level>" effort (available: ...)`; the Claude families offer `low, medium, high`, the Gemini 4 Hydrogen family `low, medium, high, xhigh`. No listed model offers `max` |
| `--model <Orchestrator ID> --effort high` | Exit 1: `--effort is not supported for model "<ID>"` |
| `--model <unknown ID>` | Exit 1: `model <ID> is not recognized as a known model or custom model in settings`, followed by the available models |
| `--mode plan`, asked to create a file | Exit 0; no file in the working directory; the CLI wrote an `implementation_plan.md` in its own state directory under `~/.gemini/antigravity-cli/brain/` and asked for review |
| CLI runtime state | Every run, in any mode, keeps its own session state under `~/.gemini/antigravity-cli/` (for example `conversations/`, `brain/`, `history.jsonl` and `cli.log`); `--log-file` moves only the log. `agy --help` shows no flag or variable that moves the rest. `agy conversations clean [flags] [id...]` deletes saved conversations, with `--dry-run` and `--yes`. The planning probes left their own conversations there; planning did not clean them |
| `--mode accept-edits`, same request | Exit 0; the file was created |
| No `--mode`, same request | Exit 0; the file was created, although the `init` event reports `permission_mode` `request-review` |
| `--mode bogus` | Exit 0; warning `unrecognized --mode value "bogus" (valid: accept-edits, auto, plan)`; the log shows the session ran in `auto` |
| `--output-format json` | One object with `conversation_id`, `status`, `response`, `duration_seconds`, `num_turns` and `usage` (`input_tokens`, `output_tokens`, `thinking_tokens`, `cache_read_tokens`, `total_tokens`) |
| Back-to-back runs | 4 of the 17 runs that reached the backend failed with exit 1, `failed to start conversation: backend returned an empty conversation id`; each model involved later succeeded with its listed ID |
| `agy agents` | Exit 0, empty output, both in a scratch directory and in a scratch Git workspace holding `.agents/plugins/radiant-probe/agents/probe-reader.md` (with `plugin.json`) and `.agents/agents/probe-reader.md`, frontmatter `name`, `description`, `subagent`, `mainAgent`, `model` and `tools` |
| `agy --agent probe-reader -p ...` in that workspace | Exit 1: `unknown agent "probe-reader" (no custom agents are available)` |
| Subagent support | The `init` event lists the tools `define_subagent`, `invoke_subagent` and `manage_subagents`, so `agy` has native, dynamically defined subagents. The built-in `migrate-agent-settings` skill documents file-defined subagents only inside a global plugin, `~/.gemini/config/plugins/<plugin-name>/agents/<name>.md`, and tells the migration to drop `model`. Planning did not write to that global directory, so no file-defined subagent path was verified |
| Browser | The `init` event lists `browser_*` tools; their effect was not probed |
| Global rules | The owner's `~/.gemini/GEMINI.md`, managed by home-manager, holds one `radiant:begin` block. Asked in plan mode, with no tool, whether its loaded rules hold that marker and name `adapters/codex/README.md`, `agy` answered `YES`. This is the model's self-report, not a load trace. The built-in `agy-customizations` skill lists `GEMINI.md` and `AGENTS.md` as rule files discovered from the working directory up to the repository root |

#### Probe provenance

These lines record the exact model IDs the probes used and printed; they are
evidence of this planning session, like the provenance lines of a
Completion report.

- `agy models`, exit 0, verbatim (tab between ID and name):

  ```text
  Fetching available models...
  gemini-4-neon-high	Gemini 4 Neon (High)
  gemini-4-neon-xhigh	Gemini 4 Neon (XHigh)
  gemini-4-neon-medium	Gemini 4 Neon (Medium)
  gemini-4-neon-low	Gemini 4 Neon (Low)
  gemini-4-carbon-medium	Gemini 4 Carbon (Medium)
  gemini-4-carbon-high	Gemini 4 Carbon (High)
  gemini-4-carbon-low	Gemini 4 Carbon (Low)
  gemini-4-hydrogen-high	Gemini 4 Hydrogen (High)
  gemini-4-hydrogen-xhigh	Gemini 4 Hydrogen (XHigh)
  gemini-4-hydrogen-medium	Gemini 4 Hydrogen (Medium)
  gemini-4-hydrogen-low	Gemini 4 Hydrogen (Low)
  gemini-pro-orchestrator-neon	Orchestrator (Neon)
  gemini-pro-orchestrator	Orchestrator (Carbon)
  gemini-pro-orchestrator-argon	Orchestrator (Argon)
  claude-opus-5-5-low	Claude Opus 5.5 (Low)
  claude-opus-5-5-medium	Claude Opus 5.5 (Medium)
  claude-opus-5-5-high	Claude Opus 5.5 (High)
  claude-sonnet-5-5-low	Claude Sonnet 5.5 (Low)
  claude-sonnet-5-5-medium	Claude Sonnet 5.5 (Medium)
  claude-sonnet-5-5-high	Claude Sonnet 5.5 (High)
  ```

- Print-mode runs, all with `-p "Reply with exactly: OK"` and
  `--print-timeout 120s` unless noted, `--mode plan` unless noted:
  - `--model gemini-4-hydrogen-low --output-format json`: exit 0,
    `"status":"SUCCESS"`, `"response":"OK\n"`.
  - `--model gemini-4-hydrogen-low --output-format stream-json`: exit 0;
    `init.model` `gemini-4-hydrogen-low`; log `Resolving model gemini-4-hydrogen-low`.
  - `--model gemini-4-hydrogen-low --effort high`: exit 1,
    `error: invalid model selection (--model "gemini-4-hydrogen-low" --effort "high"): --model gemini-4-hydrogen-low conflicts with --effort=high`.
  - `--model gemini-4-neon-high --effort max`: exit 1,
    `--model gemini-4-neon-high conflicts with --effort=max`.
  - `--model gemini-4-neon --effort high`: exit 0; `init.model`
    `gemini-4-neon`; log `Resolving model gemini-4-neon-high`.
  - `--model gemini-4-neon-high --effort high`: exit 0; `init.model`
    `gemini-4-neon-high`.
  - `--model gemini-4-neon-high`: exit 0; `init.model` `gemini-4-neon-high`.
  - `--model gemini-4-neon`: exit 1, empty conversation id; log
    `Resolving model gemini-4-neon-high`.
  - `--model claude-opus-5-5 --effort high`: exit 1, empty conversation
    id; log `Resolving model claude-opus-5-5-high`.
  - `--model claude-opus-5-5-high`: first exit 1, empty conversation id;
    then exit 0, `init.model` `claude-opus-5-5-high`, `"response":"OK\n"`.
  - `--model claude-opus-5-5 --effort xhigh --output-format json`: exit 1,
    `claude-opus-5-5 has no "xhigh" effort (available: low, medium, high)`.
  - `--model gemini-4-hydrogen --effort max --output-format json`: exit 1,
    `gemini-4-hydrogen has no "max" effort (available: low, medium, high, xhigh)`.
  - `--model claude-sonnet-5-5`: exit 0; `init.model` `claude-sonnet-5-5`;
    log `Resolving model claude-sonnet-5-5-medium`.
  - `--model gemini-pro-orchestrator-neon`: first exit 1, empty
    conversation id; then, with `--print-timeout 180s`, exit 0,
    `init.model` `gemini-pro-orchestrator-neon`, `"response":"OK\n"`.
  - `--model gemini-pro-orchestrator-neon --effort high`: exit 1,
    `--effort is not supported for model "gemini-pro-orchestrator-neon"`.
  - `--model bogus-model-x`: exit 1, `model bogus-model-x is not recognized as a known model or custom model in settings`.
  - `--model gemini-4-hydrogen-medium --mode bogus`: exit 0, the warning
    above, log `SetCycleMode called: auto`.
  - The three file-creation runs and the global rules question used
    `--model gemini-4-hydrogen-low`.

### Baseline: Radiant at the entry commit

| Check | Result |
| --- | --- |
| `python3 validators/check_repository.py` | `PASS: 69 documents; 533 local links.`, exit 0 |
| `python3 -m unittest discover -s tests` | `Ran 213 tests`, `OK` |
| Discovered adapters (`load_adapters`) | `['claude-code', 'codex']` |
| `check_dispatch.py routing` on schema 1 `{"schema": 1, "rules": [{"id": "docs-only", "when": "Docs", "use": [{"harness": "agy", "capability": "standard"}, {"harness": "codex"}]}], "default": [{"harness": "codex"}]}` | Exit 1, `{"errors": ["rule 'docs-only': harness without an adapter 'agy'"]}` |
| `check_dispatch.py routing` on schema 2 `{"schema": 2, "policy": {"rules": [{"id": "docs-only", "when": "Docs", "resolve": "docs"}], "default": "docs"}, "resolution": {"docs": [{"harness": "agy", "capability": "standard"}]}}` | Exit 1, `{"errors": ["resolution 'docs': harness without an adapter 'agy'"]}` |
| `resolve` of the schema 1 view above, rule `docs-only`, floor `standard`, `requires` `[]` | Skips `agy` and returns `codex`, `standard`, `codex:standard`, effort `None`, approval `None`; the resolver itself is not blocked, only validation is |
| `resolve` with `default` `[{"harness": "agy"}]`, floor `deep` | `{"status": "HOLD", "reasons": ["agy: harness without an adapter"]}` |
| Tests that assert the refusal | `tests/test_check_dispatch.py`: `test_schema1_agy_fallback_keeps_exact_refusal_bytes` and `test_schema2_agy_refusal_keeps_consumer_error_phrase` |
| Navigation that names each adapter | `adapters/global.template.md:5` (checked for every adapter directory by `validators/check_repository.py:74-77`), `README.md:16-18,39-40,53`, `AGENTS.md:18`, `docs/capabilities.md:11`, `docs/integration.md:14-15`, `templates/README.md:30-31` and `docs/routing.md:41-44` |

### What the probes mean for the TC-0005 shapes

1. **One model per capability does not fit the owner routing.** The four
   `agy` routes need, at `deep`, a Gemini 4 model for reads and second
   opinions, the Orchestrator for large refactors and a Claude model for
   critique, and a Gemini 4 model at a lower tier for docs. `capabilities.json`
   holds exactly one string per capability, and Demerzel's `catalog.ts:44-45`
   refuses any other value (TC-0005 section 3). Section 5, question 1.
2. **Effort is part of the model ID.** A listed ID fixes its effort and
   refuses another; an unlisted family ID takes `--effort`, but the `init`
   event then hides the effective model and an omitted effort picks a hidden
   family default; the Orchestrator refuses any effort. Section 5,
   question 2.
3. **Subagents exist but have no verified file path.** Section 5,
   question 5.
4. **Read-only roles depend on `--mode plan`.** Without it, print mode
   wrote a file; a mistyped mode runs in `auto` with exit 0. This is launch
   mechanics, which TC-0005 leaves to the operator; the adapter README
   records it so the operator does not have to rediscover it.
5. **Transient start failures happen.** Retry is the operator's; the README
   records the message.

## 4. Allowed scope

### Paths allowed to change

This list assumes the recommended answers to the questions of section 5. A
different answer to question 1, 3, 5 or 6 changes it, and the orchestrator
amends it before activation.

```text
adapters/agy/README.md
adapters/agy/capabilities.json
adapters/agy/provides.json
adapters/agy-claude/README.md
adapters/agy-claude/capabilities.json
adapters/agy-claude/provides.json
adapters/agy-orchestrator/README.md
adapters/agy-orchestrator/capabilities.json
adapters/agy-orchestrator/provides.json
adapters/global.template.md
docs/routing.example.json
docs/routing.md
docs/capabilities.md
docs/integration.md
docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md
docs/adrs/ADR-0004-routing-policy-and-resolution.md
README.md
AGENTS.md
tests/test_adapter_facts.py
tests/test_check_dispatch.py
tests/test_routing_resolution.py
docs/plans/TC-0007-agy-adapter.md
```

The nine files under `adapters/agy*/` and the ADR-0005 file are new.
ADR-0005 is the next free number at planning; TC-0006 is planned in
parallel, so if another change takes that number first, the orchestrator
renumbers it here before activation.
`adapters/global.template.md` takes the three `agy*` entries in its adapter
list, the parenthetical that starts at line 5, which may wrap over more
lines. `AGENTS.md`, `docs/capabilities.md` and `docs/integration.md` take
navigation pointers only: one link per adapter. `README.md` takes those
links in its table and setup step, and its Status sentence at lines 16-18,
which says the `agy` adapter "is planned in #29", is rewritten to say it
exists. `templates/README.md` stays read-only: its sentence that harness
configuration templates live in the Codex and Claude Code adapters stays
true, because the `agy*` adapters ship no agent template (question 5).
`ADR-0004` takes only one header line pointing to ADR-0005 (question 6).
In `tests/test_check_dispatch.py`, only the two tests of section 3 that
assert the `agy` refusal change, plus new `agy` tests.
`tests/test_adapter_facts.py` also holds the test that
`render_bootstrap.py --adapter` refuses each `agy*` adapter.

New files are staged with `git add` before each full test run:
`tests/test_repository.py` copies only `git ls-files` into its fixtures, so
an unstaged `adapters/agy*` directory makes its copy of the example fail
with `harness without an adapter`, as TC-0005 warned.

### Paths read-only

```text
adapters/codex/
adapters/claude-code/
adapters/render_bootstrap.py
validators/
constitution/
skills/
engineering/
templates/
tests/fixtures/routing-schema1.json
tests/test_repository.py
tests/test_integration.py
tests/test_dispatch_formats.py
docs/adrs/ADR-0001-delegation-roles.md
docs/adrs/ADR-0002-backend-dispatch-demerzel.md
docs/adrs/ADR-0003-demerzel-independent-core.md
docs/history/
docs/plans/ (every file except this contract)
the owner's routing.json and dotfiles
the owner's agy configuration: ~/.gemini/GEMINI.md, ~/.gemini/config/ (plugins, skills, MCP servers) and ~/.gemini/antigravity-cli/settings.json
Demerzel and every other consumer
```

`validators/` and `adapters/render_bootstrap.py` are read-only on purpose:
TC-0005's property is that a new harness arrives as adapter files. A Build
that needs to change them stops on HOLD.

### External systems allowed

- None for the Build. The orchestrator runs the real `agy` checks of
  section 11 on the owner's machine (standing decisions of section 5), and
  opens the Build PR through `gh` after the owner authorizes it.

### Network

`DENIED` for the Build. The orchestrator's `agy` checks of section 11 and
the authorized push and PR are the only network use.

### Execution units

```yaml radiant-units
units:
  - id: TC-0007.1
    role: radiant-dev
    requires: []
    objective: Add the agy adapter files from the probe record and the navigation pointers, and prove them with adapter and dispatch tests.
    writes: [adapters/agy/, adapters/agy-claude/, adapters/agy-orchestrator/, adapters/global.template.md, README.md, AGENTS.md, docs/capabilities.md, docs/integration.md, tests/test_adapter_facts.py, tests/test_check_dispatch.py]
    depends_on: []
    done_when: The suite and the repository check pass, a schema 1 and a schema 2 file naming each agy adapter validate, render_bootstrap.py refuses --adapter agy, and the codex and claude-code renders match the entry commit byte for byte.
  - id: TC-0007.2
    role: radiant-dev
    requires: []
    objective: Add the agy routes of the 2026-11-24 owner routing to the schema 2 example and its golden table.
    writes: [docs/routing.example.json, tests/test_routing_resolution.py]
    depends_on: [TC-0007.1]
    done_when: The golden test passes for the unchanged schema 1 fixture table and for the example table of section 11, including every agy row.
  - id: TC-0007.3
    role: radiant-dev
    requires: []
    objective: Document the agy adapters, the shared CLI pattern and the owner routing in routing.md and ADR-0005, and fill the Completion report with the offline evidence.
    writes: [docs/routing.md, docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md, docs/adrs/ADR-0004-routing-policy-and-resolution.md, docs/plans/TC-0007-agy-adapter.md]
    depends_on: [TC-0007.2]
    done_when: The repository check passes, the model-ID scan of section 11 finds nothing, routing.md no longer says the agy routes are outside the golden table, and section 16 holds the Build's offline evidence with a marked place for the orchestrator's real agy checks.
```

The units run in order. The independent critique is not a unit: the
orchestrator launches and collects it, never the Build (section 11), as in
TC-0005. Each unit's critique runs as `radiant-verifier` at `deep` on a
vendor different from the Build's.

## 5. Required outputs

1. Adapter directories for `agy`, following the answers to questions 1 to
   5, each with `README.md`, `capabilities.json` and `provides.json` and no
   agent template. This narrows the stated scope of #29, which lists "an
   agent template" in `adapters/agy/` and "Bootstrap support
   (`render_bootstrap.py`) where the adapter needs it". Under question 5 (A)
   the template and subagent rendering move to a named follow-up issue,
   "feat(adapters): render Radiant subagents for agy", which the
   orchestrator opens, not the Build (section 16). The owner gave the yes
   this narrowing needs on 2026-12-03, recorded in section 18. Under question 5
   (B) this output would gain `adapters/agy/agent.template.md`, a non-null
   `subagents` object in `adapters/agy/provides.json`, a renderer change in
   `adapters/render_bootstrap.py` for the plugin layout, and tests in
   `tests/test_integration.py`; sections 4, 6 and 15 forbid those paths
   today, so (B) reopens the contract before activation.
2. `docs/routing.example.json` with the `agy` rules below, still schema 2.
3. `tests/test_routing_resolution.py` asserting the two golden tables of
   section 11; `tests/test_adapter_facts.py` and
   `tests/test_check_dispatch.py` asserting the `agy` facts and the
   acceptance of `agy` rules; `tests/test_adapter_facts.py` also asserts
   that `render_bootstrap.py --adapter` refuses each `agy*` adapter.
4. Docs: `docs/routing.md` (adapter facts list, owner routing section,
   "Adding an adapter", the note for Demerzel), ADR-0005 (question 6) and
   navigation pointers.

Do not create additional artifacts without an observed need.

### Data shape: the `agy` adapters

Recommended answers: three adapters that share `cli: agy` (question 1), full
listed IDs with `efforts: []` (question 2), the names `agy`, `agy-claude`
and `agy-orchestrator` (question 3), the capability map below (question 4)
and `subagents: null` (question 5).

`adapters/agy/capabilities.json`, the Gemini 4 models:

```json
{
  "deep": "gemini-4-neon-high",
  "standard": "gemini-4-hydrogen-medium",
  "light": "gemini-4-hydrogen-low"
}
```

`adapters/agy-claude/capabilities.json`, the Claude models served by `agy`:

```json
{
  "deep": "claude-opus-5-5-high",
  "standard": "claude-sonnet-5-5-medium",
  "light": "claude-sonnet-5-5-low"
}
```

`adapters/agy-orchestrator/capabilities.json`, the one Orchestrator model
the owner routing names, at every tier:

```json
{
  "deep": "gemini-pro-orchestrator-neon",
  "standard": "gemini-pro-orchestrator-neon",
  "light": "gemini-pro-orchestrator-neon"
}
```

Each `provides.json`, identical for the three:

```json
{
  "provides": [],
  "cli": "agy",
  "efforts": [],
  "subagents": null
}
```

Basis of each value:

| Value | Basis |
| --- | --- |
| `agy:deep` | 2026-11-26 comment: large reads and second opinions; listed by `agy models`; ran in the probes |
| `agy:standard` | 2026-11-26 comment: docs or small tasks; `radiant-dev`, which runs docs units, defaults to `standard` in `agents.json`; listed by `agy models` |
| `agy:light` | Not named by the owner routing; the lowest listed level of the same family, for `radiant-research` (`light`); listed by `agy models`; ran in the probes. Question 4 |
| `agy-claude:deep` | 2026-11-26 comment: critique of a Codex Build is Claude through `agy`; the issue body names the Opus 5.5 family; `high` matches the `high` effort of today's `independent-critique` rule; ran in the probes |
| `agy-claude:standard`, `agy-claude:light` | Not named by the owner routing; `agy` lists no Haiku model, so the Sonnet family fills both; listed by `agy models`. Question 4 |
| `agy-orchestrator:*` | 2026-11-26 comment: large multi-file refactors; listed by `agy models`; ran in the probes. One model at every tier, as `codex` already maps `deep` and `standard` to one ID; a unit at any floor that is routed to large refactors gets it |
| `cli` | `herdr agent start --kind` accepts `agy`, and the binary is `agy` |
| `efforts: []` | Every ID above fixes its effort; `--effort` with another level, or any `--effort` for the Orchestrator, exits 1. TC-0005: "an empty list means no effort control", so schema 2 refuses an `agy*` candidate with an `effort` (TC-0005 owner decision 2), and schema 1 resolution omits it with its reason. This reads #29's acceptance "full `agy` model id and effort" as an ID that names its effort; the owner confirmed it under question 2, recorded in section 18 |
| `provides: []` | The `browser_*` tools exist but their effect was not probed; standing decisions below |
| `subagents: null` | No file-defined subagent path was verified; question 5 |

Each sibling README (`agy-claude`, `agy-orchestrator`) is a short page: what
it serves, that it shares the `agy` CLI, and a pointer to
`adapters/agy/README.md`. `adapters/agy/README.md` follows the shape of the
existing READMEs, without model IDs:

- **Agent entry** and **Set up the user:** the global block goes once in
  `~/.gemini/GEMINI.md`, the global rules file `agy` reads, keeping existing
  rules; `agy` reads `AGENTS.md` and `GEMINI.md` from the working directory
  up to the repository root, so a consumer's `AGENTS.md` needs no
  `agy`-specific file. Record the self-report limitation of section 3.
- **Capabilities:** the three sibling adapters, why there are three
  (question 1), and that each ID fixes its effort (question 2); models are
  read from each `capabilities.json`.
- **Subagents:** `agy` has native dynamic subagents, but Radiant renders
  none for it (question 5), so a capability override runs in the
  orchestrator's session, as rule 5 of the delegation skill says.
- **Launch facts for the operator:** `--model` with the ID from
  `capabilities.json`, no `--effort`; read-only roles use `--mode plan`; an
  unrecognized `--mode` runs in `auto` with exit 0, so the operator passes
  the mode verbatim; the transient `backend returned an empty conversation id`
  exit 1; `--output-format json` for machine output.
- **Usage measurement:** per round, `usage.total_tokens` and
  `duration_seconds` of the `--output-format json` result; the `init` event
  of `stream-json` confirms the effective model. Not billed cost, and not
  comparable to another harness's numbers.
- **Undo:** remove the block from `~/.gemini/GEMINI.md`; no subagent files
  exist to remove.
- Behavior "checked with `agy` 1.5.23 on 2026-12-03", as the existing
  READMEs date theirs.

### Data shape: the routing example

The example stays schema 2. By the standing decisions below, the
`independent-critique` rule moves in place to `agy-claude`. Rules `build`,
`bug-fix` and `frontend`, the `default`, and the `implementation`,
`investigation`, `interface` and `judgment` entries stay byte for byte;
`plans-and-contracts` changes only its `why`, below. The changed and new
parts:

```json
{
  "id": "independent-critique",
  "when": "Critique of a Codex Build",
  "capability": "deep",
  "approval": "human",
  "resolve": "critique",
  "why": "Owner routing (2026-11-24): Claude through agy, a vendor different from the Codex Build"
},
{
  "id": "docs-only",
  "when": "Documentation-only and small units",
  "resolve": "documentation",
  "why": "Owner routing (2026-11-24): agy at the unit floor; its standard model serves docs"
},
{
  "id": "large-refactor",
  "when": "Large multi-file refactors",
  "capability": "deep",
  "resolve": "refactoring",
  "why": "Owner routing (2026-11-24): the agy Orchestrator"
},
{
  "id": "second-opinion",
  "when": "Large reads and second opinions, including the second opinion on plans and Task Contracts",
  "capability": "deep",
  "resolve": "wide-reading",
  "why": "Owner routing (2026-11-24): agy on its deep model"
}
```

```json
"critique": [{ "harness": "agy-claude" }],
"documentation": [{ "harness": "agy" }],
"refactoring": [{ "harness": "agy-orchestrator" }],
"wide-reading": [{ "harness": "agy" }]
```

The new rules follow `independent-critique` in `policy.rules`; the new
entries follow `judgment` in `resolution`. No `agy*` candidate has an
`effort`. No rule has a fallback candidate: the owner routing names none, and
the validator refuses a missing adapter before resolution, so a fallback is
reached only through `requires` or the floor.

`plans-and-contracts` replaces its `why`, "Second opinion uses agy once its
adapter exists", which goes stale once the adapter lands, with
"Owner routing (2026-11-24): Claude Code at high effort on its deep model;
the second opinion is a separate unit, routed by second-opinion". Its `id`,
`when`, `capability` and `resolve` stay; the golden test and the fold
comparison ignore `why`.

### Adding an adapter for a CLI that serves several model families

Under the recommended answer to question 1, `docs/routing.md` "Adding an
adapter" and ADR-0005 state the pattern: an adapter is one model family on
one harness CLI; several adapters may share a `cli`; each still maps exactly
the three capabilities and holds its own `efforts`; a harness name in a
routing rule names an adapter, not a CLI. This needs no change to the
discovery, the validators, the resolver, the renderer or either schema, as
TC-0005 proved with its fixture adapter. The limit stays stated: each
adapter adds navigation lines.

### Note for Demerzel

The follow-up is [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60);
this Build changes no Demerzel file. `docs/routing.md` "Note for Demerzel"
gains: the three `agy*` adapters share `cli: agy`, so a backend that maps
harness to launch kind through `cli` launches all three as herdr kind `agy`;
its launch and flag branches in `src/herdr/backend.ts` can key on `cli`
rather than on the adapter name, so a later `agy*` sibling needs no backend
edit; `efforts: []` means the backend passes no `--effort`; and read-only
roles need `--mode plan`. Until #60, Demerzel's `KIND` table has no `agy` entry,
so it refuses an `agy*` harness with a message that names it, which TC-0005
already requires. Dispatch through Demerzel waits for
faelplg/demerzel#61; today the orchestrator dispatches `agy` directly
through herdr.

### Standing decisions

These are the author's proposals where the issue, TC-0005 or the probes
already settle the choice. They are not owner decisions; each stands unless
the owner overturns it in review.

| Decision | Choice | Basis |
| --- | --- | --- |
| No code change | `validators/`, `adapters/render_bootstrap.py` and both schemas stay as they are; a Build that needs a change stops on HOLD | TC-0005 "Adding an adapter": a harness that serves one model per capability "needs only its directory" |
| `provides` | `[]` for every `agy*` adapter; declaring `browser` waits for a probe of the browser tools' effect, in its own issue | radiant-cycle: probe the effect, "not just their presence"; section 3 saw the tools listed only |
| The frozen schema 1 fixture | `tests/fixtures/routing-schema1.json` and its table stay unchanged; the new rows apply to the example only | TC-0005 owner decision 8: the fixture is immutable historical evidence |
| The two `agy` refusal tests | Retarget them to a harness name that has no adapter, keeping the exact bytes and the phrase `harness without an adapter`, and add tests that `agy` rules now validate | Their purpose, in TC-0005 section 11, is the refusal of a harness without an adapter despite a fallback; `agy` stops being one |
| Launch mechanics | Flags such as `--mode plan`, `-p` and `--print-timeout` stay the operator's; the adapter README records the probed behavior, and no adapter key holds them | TC-0005 note for Demerzel: launch mechanics "are backend code, not harness facts" |
| No fallback in the `agy` rules | One candidate per rule, as every rule of the example has today | The owner routing names none; section 5 above |
| Model IDs in docs | `docs/routing.md` names harness, capability and effort for the `agy` routes and points to the adapters, with no model ID | TC-0005 owner decision 4 |
| The critique rule of the example | `independent-critique` moves in place to `agy-claude` at `deep`, keeping its `id`, `when`, `capability` and `approval: human`; its three example rows change, and the frozen fixture rows do not | Issue #29 scope: `docs/routing.md` and `docs/routing.example.json` "show an `agy` rule, including critique of a Codex build by Claude through `agy`"; the rule's current `why` calls it a "Stand-in until the agy adapter can serve this rule" |
| Who runs the real `agy` checks | The orchestrator, on the owner's machine, after the Build and before the critique (section 11); the Build never runs `agy` | Section 4: the Build has `Network: DENIED`, and the checks need the owner's authenticated `agy`, which must not be exposed inside the Codex Build sandbox; TC-0005 likewise kept its check of the owner's file with the orchestrator as a boundary, not an owner question |

### Questions for the owner

Each question is a plain choice; option (A) is the recommended one,
with the reason. The owner answered all six on 2026-12-03, choosing (A)
each time; [section 18](#18-owner-decisions) is the record of the answers,
in the owner's own words. The questions and options stay here as the
record of what was asked.

1. **How `agy` serves more than one model per capability.**
   - (A) Three sibling adapters that share `cli: agy`, one per model family:
     `agy` (Gemini 4), `agy-claude` and `agy-orchestrator`. Consequence:
     data files only, no validator, resolver, renderer or schema change;
     Demerzel's readers keep their inputs; each adapter has one vendor,
     which #64 can use; a harness name in routing names an adapter, not a
     CLI; three README files and three entries in the global block's
     adapter list.
   - (B) One `agy` adapter with named model variants: a new key in the
     adapter facts and a new candidate key in schema 2. Consequence: one
     directory; a validator, fold and resolver change and an ADR; the
     folded output gains a candidate key that Demerzel's current readers do
     not know: unless they refuse it, `route.ts:56` reads
     `models[capability]` and dispatches the capability's model instead of
     the variant, which breaks TC-0005's compatibility guarantee until #60.
   - (C) One `agy` adapter with one model per capability now, and the
     Orchestrator and Claude routes left to a follow-up issue. Consequence:
     the smallest change; large refactors and the critique by Claude through
     `agy` stay unserved, which is the first reason #29 gives.
   - Recommendation: (A). It meets every `agy` route of the owner routing
     with the property TC-0005 built, and adds no code path.
2. **How effort is expressed for `agy`, and how #29's acceptance reads.**
   Issue #29's acceptance says: "A routing rule with
   `{ "harness": "agy", ... }` resolves to a full `agy` model id and
   effort."
   - (A) `capabilities.json` holds the full listed IDs, which fix the
     effort, and `provides.json` has `efforts: []`. Consequence: the launched
     ID is the effective model, which `agy models` lists and the `init`
     event reports; no hidden family default; schema 2 refuses an effort on
     an `agy*` candidate; a route that wants another effort on the same tier
     needs another adapter. This option reinterprets the acceptance line:
     the resolved `effort` is `None` for every `agy*` route, so under (A)
     it reads "resolves to a full `agy` model ID whose listed name fixes the
     effort; the resolved `effort` is `None`, and no `--effort` is passed".
     The owner must confirm that reading, recorded in section 18, before
     activation.
   - (B) `capabilities.json` holds unlisted family IDs, and `efforts` lists
     what each family offers (`low` to `xhigh` for Gemini 4, `low` to `high`
     for Claude, `[]` for the Orchestrator). Consequence: effort is set per
     rule; the launched ID is not the effective one, so provenance needs
     the `--log-file` line; an omitted effort picks a family default that
     differs by family. Under (B) the acceptance reads "resolves to an `agy`
     family model ID and an effort from the adapter's `efforts`; the full
     listed ID is the family ID plus that effort, which the CLI forms at
     launch". That meets "and effort" literally, but the resolved model is
     not the full listed ID, and the Orchestrator adapter still resolves
     with no effort.
   - Recommendation: (A). Provenance stays exact, as the Claude Code README
     requires ("Aliases are not used, so the evidence identifies the
     effective model"), and no owner route needs two efforts on one tier.
     The reinterpretation is stated rather than silent, and section 12
     tests the reading the owner confirms.
3. **The names of the adapters, under 1 (A).**
   - (A) `agy`, `agy-claude`, `agy-orchestrator`. Consequence: the issue's
     acceptance rule `{"harness": "agy"}` names the Gemini 4 adapter; the
     bare name means the Gemini family.
   - (B) `agy-gemini`, `agy-claude`, `agy-orchestrator`, with no bare
     `agy`. Consequence: every name says its family; the issue's literal
     acceptance rule would be refused, so its acceptance is read as "an
     `agy*` harness".
   - Recommendation: (A). It meets the issue's acceptance as written, and the
     names land in every user's `routing.json`, so they should not change
     later.
4. **The capability map values that the owner routing does not name.**
   The routing names `agy:deep`, `agy:standard`, `agy-claude:deep` and the
   Orchestrator; the data shape above proposes the rest.
   - (A) As the data shape above: `agy:light` the Hydrogen `low` ID;
     `agy-claude:standard` and `:light` the Sonnet 5.5 `medium` and `low`
     IDs; the Orchestrator at every tier. Consequence: each tier gets a
     lighter model where one exists; two of those IDs are not yet in any
     owner route.
   - (B) Only models the owner routing names: `agy:light` equals
     `agy:standard`, and `agy-claude` maps the Opus `high` ID at every tier.
     Consequence: no model the owner has not chosen; lighter units get
     heavier models and use more of the agy quota.
   - Recommendation: (A), as a proposal the owner can correct per value; a
     value can change later with one file edit.
5. **Subagents for `agy`, and the scope of #29.** Issue #29's scope lists
   "an agent template" in `adapters/agy/` and bootstrap support "where the
   adapter needs it".
   - (A) `subagents: null` now, with no agent template, and the template
     and subagent rendering move to a named follow-up issue,
     "feat(adapters): render Radiant subagents for agy", opened by the
     orchestrator, not the Build, which first verifies a file-defined
     subagent path and a per-agent model. Consequence: this option narrows
     #29's stated scope, so it needs the owner's explicit yes, recorded in
     section 18, before activation; no renderer change; `--adapter agy` is
     refused; a capability override on `agy` runs in the orchestrator's
     session.
   - (B) Ship a template and render the six profiles now, as a plugin whose
     destination the user passes to `--agents-dir`, for example under
     `~/.gemini/config/plugins/`. Consequence: the Required outputs gain
     `adapters/agy/agent.template.md`, a non-null `subagents` object in
     `adapters/agy/provides.json`, a `render_bootstrap.py` change for
     `plugin.json` and the `agents/` folder, and tests in
     `tests/test_integration.py` (section 5, output 1); all of that targets
     an unverified format whose documentation drops `model`, so a profile's
     capability may not hold; sections 4, 6 and 15 forbid those paths, so
     this contract is reopened before activation.
   - Recommendation: (A). Section 3 found no working file-defined path, and
     rendering a model that the CLI may ignore would break the delegation
     skill's model-per-profile rule. The narrowing is stated rather than
     silent: the follow-up issue carries the rest of #29's scope.
6. **ADR.**
   - (A) A new ADR-0005 records that an adapter is one model family on one
     harness CLI, that adapters may share a `cli`, and that an ID that fixes
     its effort goes with `efforts: []`; ADR-0004 gets one header line
     pointing to it. Consequence: the structural decision lives where
     `AGENTS.md` says structural decisions live; ADR-0004's "remain in #29"
     has an answer.
   - (B) No ADR; `docs/routing.md` and this contract record it. Consequence:
     one document fewer; ADR-0004 keeps saying the question is open.
   - Recommendation: (A), as TC-0005 did for the routing split.

## 6. Non-goals

This task must **not**:

- change the owner's `~/.config/radiant/routing.json` or faelplg/dotfiles;
  that follows in its own PR after this lands (#29 out of scope);
- add or check the rule that the verifier's vendor differs from the
  author's, or record a vendor per adapter; that is #64;
- change Demerzel, AIKM or another consumer, or dispatch through Demerzel;
- change any validator, `adapters/render_bootstrap.py`, either routing
  schema, the `codex` or `claude-code` adapter files, any agent template or
  the frozen schema 1 fixture;
- render `agy` subagents (question 5), or write to the owner's `agy`
  configuration: `~/.gemini/GEMINI.md`, `~/.gemini/config/` (plugins,
  skills, MCP servers) and `~/.gemini/antigravity-cli/settings.json`. The
  runtime state that `agy` itself writes under `~/.gemini/antigravity-cli/`
  on every run is not configuration; the orchestrator's real checks of
  section 11 list it before and after and record it;
- add a key to `provides.json` or `capabilities.json` for launch flags or
  for more than one model per capability (question 1);
- declare `browser` or another requirement for `agy`;
- start an `agy` session for anything but the short checks of section 11;
- update the living pages in `faelplg/design-systems`; `AGENTS.md` asks for
  that after an adapter or ADR change, so the orchestrator tracks it as a
  follow-up issue.

Finding an improvement outside this scope does not authorize implementing it.

Record it as an observation or a Learn Back candidate.

# 7. Functional requirements

- [x] `load_adapters` discovers `agy`, `agy-claude` and `agy-orchestrator` next to `claude-code` and `codex`, and each `agy*` adapter has `cli` `agy`, `efforts` `[]`, `provides` `[]` and `subagents` `null`; the `agy-orchestrator` map holds one ID at every tier. Tests read the IDs from the files and never write them.
- [x] Every model ID in an `agy*` `capabilities.json` is the section 5 value and a row of the section 3 `agy models` output, shown by readback and by the orchestrator's real `agy` checks of section 11, not by a test that copies IDs.
- [x] `check_dispatch.py routing` accepts a schema 1 file whose rule names `agy` then `codex`, and prints it back byte for byte.
- [x] `check_dispatch.py routing` accepts a schema 2 file whose resolution names each `agy*` adapter, and refuses one whose `agy*` candidate has an `effort`, with the text `not listed in adapter efforts`, the rule or entry and the harness named.
- [x] `resolve` of a rule naming `agy` returns `agy`, the resolved capability and the full model ID from `adapters/agy/capabilities.json`, with effort `None`, the reading of #29's acceptance that the owner confirmed under question 2 (A), recorded in section 18; for a schema 1 `agy` candidate with an effort, it returns the effort omitted with its reason.
- [x] A harness name with no adapter keeps the refusal bytes and phrase that TC-0005's two tests asserted for `agy`.
- [x] `render_bootstrap.py --adapter agy` (and each sibling) is refused as an invalid choice, asserted in `tests/test_adapter_facts.py`, and the `codex` and `claude-code` renders are byte for byte the entry commit's.
- [x] The global block names `adapters/agy/README.md`, `adapters/agy-claude/README.md` and `adapters/agy-orchestrator/README.md`, and differs from the entry commit's only in its adapter list.
- [x] `resolve` gives the schema 1 golden table of section 11 for the frozen fixture and the example golden table of section 11 for the new example, through the library and through the `check_dispatch.py routing` stdout.
- [x] `fold` of the new example equals the frozen fixture, except `schema` and `why`, for every rule the fixture has except `independent-critique`, and for `default`.
- [x] No file outside `adapters/*/capabilities.json`, `docs/plans/`, `docs/history/`, `docs/adrs/ADR-0001-delegation-roles.md` and `tests/fixtures/routing-schema1.json` names a model ID of any adapter.

# 8. Engineering Check

| Baseline                          | Status           | Application in this task | Evidence          |
| --------------------------------- | ---------------- | ------------------------ | ----------------- |
| EB-01 Deliberate complexity       | `REQUIRED`       | Data files and docs only; no new key, command, schema field or code path | `git diff --name-only` against section 4; review |
| EB-02 Correctness and contracts   | `REQUIRED`       | Every `agy` fact comes from a probe; the existing golden rows hold; Demerzel's readers keep their inputs | Golden tests; real-CLI checks of section 11 |
| EB-03 Verification and tests      | `REQUIRED`       | Test-first for each unit, failing-before evidence, mutation proof of every new assertion | Commands in section 11 |
| EB-04 Security and privacy        | `REQUIRED`       | Nobody writes the owner's `agy` configuration (`~/.gemini/GEMINI.md`, `~/.gemini/config/`, `~/.gemini/antigravity-cli/settings.json`) or `routing.json`; the Build never runs `agy`; the runtime state the CLI writes under `~/.gemini/antigravity-cli/` during the orchestrator's checks is listed before and after, its new paths recorded, and only the checks' own conversations cleaned; read-only roles documented with `--mode plan`; probes run outside the repository | Readback; `git status --porcelain`; the state listings in section 16 |
| EB-05 Maintainability             | `REQUIRED`       | A model rename touches one `capabilities.json`; no adapter name enters code | `rg` of section 11 |
| EB-06 Dependencies                | `REQUIRED`       | Standard library only; `agy` is a harness, not a Radiant dependency | Diff review |
| EB-07 Diagnosis                   | `REQUIRED`       | An effort on an `agy*` candidate is refused naming rule, harness and effort | Assertion on message text |
| EB-08 Experience and efficiency   | `APPLICABLE`     | An `agy` user sets up the global block and writes a rule from the README and `docs/routing.md` alone | Readback against section 3 |

### Practices

| Practice | Serves | Why it applies here | Evidence |
| --- | --- | --- | --- |
| `tdd` | EB-03 | The golden rows and the adapter facts are known before any file is added | Failing runs before each unit's files, in the Completion report |
| `test-strategy` | EB-03 | Facts are unit tested; the gates are proven at their CLI boundary; the real CLI is checked by the orchestrator | `tests/test_adapter_facts.py`, `tests/test_check_dispatch.py`, `tests/test_routing_resolution.py`; section 11 |
| `solid-ocp` | EB-05 | A new harness extends Radiant through data, not code | `validators/` and `adapters/render_bootstrap.py` unchanged |
| `adr` | EB-01 | Several adapters sharing one CLI changes what "an adapter" means | ADR-0005, under question 6 (A) |

# 9. Project-specific constraints

Taken from `AGENTS.md` and the earlier contracts:

- Python 3.9+, standard library only, in any test change.
- English, plain hyphen, no em or en dash, no horizontal dividers in new text.
- Validators stay read-only.
- No absolute personal path in any Markdown file; the repository check
  refuses them. Write `~/.gemini/...` for the owner's `agy` files.
- Model IDs only in `adapters/*/capabilities.json` and in reports; tests
  read models from the adapters, as `tests/test_routing_resolution.py`
  already does.

# 10. Dependency policy

### New runtime dependency allowed?

`NO`

# 11. Verification plan

## Automated

```text
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s tests -p test_routing_resolution.py -v
python3 validators/check_contract.py docs/plans/TC-0007-agy-adapter.md
python3 validators/check_dispatch.py units docs/plans/TC-0007-agy-adapter.md
python3 validators/check_dispatch.py routing docs/routing.example.json
git show 4e4ff16d43ea83c589b3557cea99227029f7769a:docs/routing.example.json | cmp - tests/fixtures/routing-schema1.json
python3 adapters/render_bootstrap.py --adapter agy --agents-dir "$(mktemp -d)/agents"
python3 adapters/render_bootstrap.py --adapter agy-claude --agents-dir "$(mktemp -d)/agents"
python3 adapters/render_bootstrap.py --adapter agy-orchestrator --agents-dir "$(mktemp -d)/agents"
git diff --check
git diff --cached --check
```

Each of the three `render_bootstrap.py` commands must exit 2 with
`invalid choice` and create no file; every other command exits 0. Stage new
files with `git add` before the full test run (section 4).

## Golden tables

The schema 1 table of TC-0005 section 11 stays exactly as it is and is
asserted on `tests/fixtures/routing-schema1.json` only: 18 rows with
`requires` `[]` and 18 `HOLD` rows with `["browser"]`.

The example table is asserted on `fold(docs/routing.example.json)` and on
the parsed stdout of `check_dispatch.py routing docs/routing.example.json`.
In the model column, `agy:deep` means the `deep` value of
`adapters/agy/capabilities.json`, which the test reads from the file and
never writes as an ID. With `requires` `[]`:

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
| `independent-critique` | `deep` | `agy-claude` | `deep` | `agy-claude:deep` | none | `human` |
| `independent-critique` | `standard` | `agy-claude` | `deep` | `agy-claude:deep` | none | `human` |
| `independent-critique` | `light` | `agy-claude` | `deep` | `agy-claude:deep` | none | `human` |
| `docs-only` | `deep` | `agy` | `deep` | `agy:deep` | none | none |
| `docs-only` | `standard` | `agy` | `standard` | `agy:standard` | none | none |
| `docs-only` | `light` | `agy` | `light` | `agy:light` | none | none |
| `large-refactor` | `deep` | `agy-orchestrator` | `deep` | `agy-orchestrator:deep` | none | none |
| `large-refactor` | `standard` | `agy-orchestrator` | `deep` | `agy-orchestrator:deep` | none | none |
| `large-refactor` | `light` | `agy-orchestrator` | `deep` | `agy-orchestrator:deep` | none | none |
| `second-opinion` | `deep` | `agy` | `deep` | `agy:deep` | none | none |
| `second-opinion` | `standard` | `agy` | `deep` | `agy:deep` | none | none |
| `second-opinion` | `light` | `agy` | `deep` | `agy:deep` | none | none |
| default | `deep` | `codex` | `deep` | `codex:deep` | `medium` | none |
| default | `standard` | `codex` | `standard` | `codex:standard` | `medium` | none |
| default | `light` | `codex` | `light` | `codex:light` | `medium` | none |

With `requires` `["browser"]`, every row above is `HOLD` with one reason:
the adapter's `provides` does not cover `browser`. An unknown rule id is an
error.

How the `agy` rows of the owner routing enter the table: each `agy` route of
`docs/routing.md` becomes one rule of the example, and each rule gives three
rows, one per floor, plus three `HOLD` rows. The 15 rows of `build`,
`bug-fix`, `frontend`, `plans-and-contracts` and the default are the schema 1
table's rows, unchanged; `independent-critique` is the only changed rule,
moved in place to `agy-claude` by the standing decisions of section 5.

The test keeps one expected-row list per table and shares the assertion
helper. `test_fold_matches_baseline_except_schema_and_why` compares only the
rules the fixture has, except `independent-critique`, and `default`.

## Real `agy` checks, by the orchestrator

The Build has no network (section 4). After the Build and before the
critique, the orchestrator runs, on the owner's machine, with `agy` 1.5.23
or newer, and records each command, exit code and the relevant output line
in the place the Build leaves for them in section 16:

```text
STATE="$(mktemp -d)"
find ~/.gemini/antigravity-cli -mindepth 1 -maxdepth 2 | sort > "$STATE/before.txt"
agy --version
agy models
agy -p "Reply with exactly: OK" --model <ID> --mode plan --output-format json --print-timeout 180s --log-file "$STATE/<ID>.log"
find ~/.gemini/antigravity-cli -mindepth 1 -maxdepth 2 | sort > "$STATE/after.txt"
comm -13 "$STATE/before.txt" "$STATE/after.txt"
agy conversations clean --dry-run <conversation_id>...
agy conversations clean --yes <conversation_id>...
find ~/.gemini/antigravity-cli -mindepth 1 -maxdepth 2 | sort > "$STATE/cleaned.txt"
comm -13 "$STATE/before.txt" "$STATE/cleaned.txt"
```

The timeout is 180 seconds for every ID, because the Orchestrator probe of
section 3 needed more than 120.

The `agy -p` command runs once per distinct ID of the three `agy*`
`capabilities.json` files, from a temporary directory outside the
repository. Each ID must be a row of `agy models`, and each run must end
with `"status":"SUCCESS"`; a run that fails with
`backend returned an empty conversation id` is retried once, and both runs
are recorded. A missing ID or a second failure is HOLD.

`agy` writes its own runtime state under `~/.gemini/antigravity-cli/` on
every run, and `agy --help` (1.5.23) shows no flag or environment variable
that moves it; `--log-file` moves only the log, so the commands send it to
the temporary directory. That state is not the owner's configuration, which
no step writes. The `find` listings hold paths only, never file contents.
The orchestrator records in section 16 the new paths of
`comm -13 before after`, and notes that existing files such as
`history.jsonl` may also have grown, which a path listing does not show.

Cleanup uses only the CLI's own command, on exactly the `conversation_id`
values that the check runs printed, first with `--dry-run`, then with
`--yes`; it never uses `--older-than`, `--min-size` or `--keep-recent`,
which could match the owner's other conversations. The second comparison,
`comm -13 before cleaned`, records whatever the command left; those paths
stay in place and are listed in section 16, because deleting files by hand
under the owner's `~/.gemini/` is outside this contract.

## Focused verification

- Every item of section 7 has a test or a named check. Format tests run on
  data; command tests run the real command, as `tests/test_check_dispatch.py`
  does.
- Failing-before: each new test is run before its adapter file or example
  change and seen to fail, and the Completion report shows each run. New
  facts tests fail because the `agy*` directories do not exist; golden tests
  fail because the example has no `agy` rules.
- Mutation proof, after each commit and one change at a time: add `high`
  to the `efforts` of `adapters/agy/provides.json`; give one tier of
  `adapters/agy-orchestrator/capabilities.json` another ID; give the
  `docs-only` candidate `capability: standard`; drop the rule `capability`
  of `second-opinion`; point `critique` back to `claude-code`; set
  `subagents` of `adapters/agy/provides.json` to the valid object
  `{"template": "README.md", "extension": ".md", "read_access": ""}`, which
  passes `validate_provides` and so isolates the `subagents` `null` and
  render refusal assertions; remove the `agy-claude` entry from the global
  block's adapter list. Commit before
  mutating; see the named test or gate fail; restore with
  `git checkout -- <file>`; see the suite pass; gate each step on the exit
  code. The report names the test each mutation broke.
- Byte comparisons, saved at the entry commit and at the end, compared with
  `cmp` or `diff -r`: `check_dispatch.py routing tests/fixtures/routing-schema1.json`;
  `render_bootstrap.py --adapter codex --agents-dir <new temporary directory>`
  and the same for `--adapter claude-code`; and `render_bootstrap.py`
  alone, where `diff` shows only the adapter list. The rendered files embed
  the checkout's absolute path, so the entry outputs are rendered in the
  Build's own checkout before its first change, and saved outside the tree,
  so that both renders share one root.
- `rg` over `validators/` and `adapters/render_bootstrap.py` finds no
  `agy`; `git diff --name-only <entry>..HEAD` shows neither path.
- Model-ID scan: `rg` over the tree, outside `adapters/*/capabilities.json`,
  `docs/plans/`, `docs/history/`, `docs/adrs/ADR-0001-delegation-roles.md`
  and `tests/fixtures/routing-schema1.json`, finds no model ID of any
  adapter, including the `agy*` IDs. The `agy*` READMEs and ADR-0005 are
  inside the scan.

## Readback

After execution:

- reopen each new adapter file, the example, `docs/routing.md` and ADR-0005,
  and compare every `agy` fact with section 3;
- run the README's setup steps in the reader's head against section 3: the
  global rules file, `--mode plan` for read roles, no `--effort`;
- confirm that no path outside the Allowed scope changed, against the entry
  commit, including committed, staged, unstaged and untracked changes
  (`git diff --name-only <entry>..HEAD` and `git status --porcelain`).

## Independent critique

`REQUIRED`

- `radiant-verifier` at `deep`, independent of the author as
  [Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence)
  requires: neither the Build session nor the session that wrote this
  contract. It runs on a model from a vendor different from the Build's, the
  routing choice of the 2026-11-24 owner routing, not a rule this contract
  adds ([delivery flow](../delivery-flow.md#5-independent-critique)).
- It checks the result against this contract, issue #29's acceptance and
  the owner's answers in section 18, compares every `agy` fact with
  section 3, and re-derives by hand at least the `independent-critique`,
  `docs-only` at `standard` and `large-refactor` at `light` rows of the
  example table.
- Launched and collected by the orchestrator, never by the Build. The
  orchestrator records role, capability, harness, full model ID and command
  in the Completion report's provenance.
- External prerequisites: the chosen harness installed and authenticated on
  the owner's machine; `agy` for the real checks above.

# 12. Acceptance criteria

The task can only be declared `DONE` when:

- [x] a routing rule with `{"harness": "agy"}` validates and resolves as issue #29's acceptance reads under the answer to question 2 of section 5, confirmed by the owner in section 18: under (A), to the full listed model ID of `adapters/agy/capabilities.json` for the resolved capability, whose name fixes the effort, with resolved `effort` `None`; under (B), to the family ID of that file and an effort from the adapter's `efforts` (issue #29);
- [x] `python3 -m unittest discover -s tests -v` passes, with the `agy` facts, dispatch and golden tests of section 7 (issue #29);
- [x] `python3 validators/check_repository.py` passes and `check_dispatch.py routing docs/routing.example.json` exits 0 (issue #29);
- [x] both golden tables of section 11 hold: the schema 1 table on the unchanged fixture, and the example table with every `agy` row;
- [x] `docs/routing.md` and the example show an `agy` rule, including critique of a Codex Build by Claude through `agy` (issue #29);
- [x] `cmp` shows the `codex` and `claude-code` renders and the schema 1 routing output unchanged, and the global block changed only in its adapter list;
- [x] `git diff --name-only <entry>..HEAD` shows no file in `validators/`, `adapters/render_bootstrap.py`, `adapters/codex/`, `adapters/claude-code/` or `tests/fixtures/`;
- [x] the orchestrator's real `agy` checks of section 11 pass and are recorded with their output, with the new runtime paths under `~/.gemini/antigravity-cli/`, the cleanup result and the paths it left;
- [x] the model-ID scan of section 11 finds nothing outside its exclusions;
- [x] the Completion report lists the follow-up issues of section 16 for the orchestrator to open: the owner's dotfiles routing, the living pages, and, under the recommended answers, `agy` subagents and the `browser` probe;
- [ ] all applicable checks in section 11 pass;
- [x] there was no change outside the Allowed scope;
- [x] relevant limitations are recorded;
- [x] the final evidence was read, not just presumed from the exit code.

# 13. HOLD conditions

Stop and ask for a decision when:

- a question for the owner in section 5 has no answer recorded in section
  18, or the Build would need to depart from an answer;
- an `agy` fact needs a value that section 3 does not hold, or the real
  checks of section 11 show an ID missing from `agy models` or failing twice;
- the Build needs to change a validator, `adapters/render_bootstrap.py`,
  either schema or the schema 1 fixture;
- a row of the schema 1 golden table, or one of the 15 example rows of
  `build`, `bug-fix`, `frontend`, `plans-and-contracts` and the default,
  would change, or the example changed on `main` between the planning
  baseline and the entry commit;
- the design needs a vendor rule (#64), a Demerzel change or the owner's
  `routing.json`;
- the agent would need to write outside the authorized paths;
- the minimal solution no longer fits the contract.

`HOLD` is a valid result.

# 14. FAIL conditions

Mark `FAIL` when:

- acceptance criteria cannot be met;
- a row of the schema 1 golden table, or one of the 15 example rows of
  `build`, `bug-fix`, `frontend`, `plans-and-contracts` and the default,
  changes;
- the `codex` or `claude-code` renders or the schema 1 routing output
  change;
- verification shows a material regression in the existing checks;
- `agy` cannot serve a route of the owner routing with the models it lists,
  which makes the goal impossible within this contract.

Do not disguise `FAIL` as `DONE WITH NOTES`.

# 15. Change budget

The agent may:

- add the adapter files, example rules, tests and docs of sections 4 and 5;
- retarget the two `agy` refusal tests as the standing decisions say;
- update directly affected navigation pointers.

The agent may not, without HOLD:

- change a validator, the renderer, a schema, the `codex` or `claude-code`
  adapters or an agent template;
- add keys to `provides.json` or `capabilities.json`, or rules beyond the
  four `agy` routes;
- refactor tests beyond the golden table split and the `agy` tests.

# 16. Completion report

### Status

`DONE` for the authorized offline Build; contract status `VERIFY` on
2026-12-03. All three units are implemented. Final acceptance belongs to the
orchestrator. The real agy checks and independent critique that the offline
return awaited are now recorded below; the round 1 corrections await the
orchestrator's readback. No new owner decision is requested.

### Changed

- `c477638` - activation: contract header and activation paragraph, lines 7,
  13 and 27-32, with the supplied authorization and entry commit.
- `ecf6589` - TC-0007.1: the nine `adapters/agy*/` files (each from line 1),
  with setup and launch facts in `adapters/agy/README.md:8,22,67`; navigation
  in `adapters/global.template.md:5`, `README.md:16,41,56`, `AGENTS.md:18`,
  `docs/capabilities.md:11` and `docs/integration.md:14`; behavior tests in
  `tests/test_adapter_facts.py:57,71,83` and
  `tests/test_check_dispatch.py:147,179,188,198,214`.
- `8f539ff` - TC-0007.1 readback correction: keep the capability index's
  harness links within one Markdown table row (`docs/capabilities.md:11`)
  and correct list punctuation in `AGENTS.md:18` and `docs/integration.md:14`.
- `3b1772f` - TC-0007.2: `docs/routing.example.json:27` onward adds the agy
  rules and resolution entries; `tests/test_routing_resolution.py:26,32,85`
  separates historical and current tables and preserves the shared fold rows.
- `b2c4451` - TC-0007.3: `docs/routing.md:41,177,200,230` documents
  the families, shared CLI pattern, backend boundary and owner routes;
  `docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md:1` records the owner
  decision; ADR-0004 gains only its header pointer at line 8. This contract's
  header, checklists and section 16 record delivery state and evidence.

- Correction round, this commit: findings 1-9 correct effort semantics,
  timeout and discovery provenance, the ADR pointer, Build completion state,
  historical line references, the Demerzel issue reference, adapter discovery
  extensibility and navigation layout. The supplied live evidence and
  critique provenance are recorded below; finding 10 remains a follow-up.

### Verification evidence

The Build's commands ran locally without network or agy. The separately
supplied orchestrator results are attributed in "Real agy checks" below.
Ephemeral logs and entry snapshots are under `/tmp/tecbot-wave1/tc0007-evidence/`; they are local
supporting evidence, not durable repository artifacts. The summary below is
persisted here so it does not depend on those temporary files surviving.

| Check | Observed result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py` | Exit 0; 75 documents, 610 local links, including the completed report |
| `python3 -m unittest discover -s tests -v` | Exit 0; 219 tests, OK, one pre-existing optional PyYAML comparison skipped because PyYAML is absent |
| `python3 -m unittest discover -s tests -p test_routing_resolution.py -v` | Exit 0; 17 tests, OK; historical 18 selections and 18 browser HOLDs, current 27 selections and 27 browser HOLDs, both library and command views |
| `python3 validators/check_contract.py docs/plans/TC-0007-agy-adapter.md` | Exit 0; PASS |
| `python3 validators/check_dispatch.py units docs/plans/TC-0007-agy-adapter.md` | Exit 0; all three units parsed |
| `python3 validators/check_dispatch.py routing docs/routing.example.json` | Exit 0; folded view contains all eight rules and default |
| Each `render_bootstrap.py --adapter agy`, `agy-claude`, `agy-orchestrator` with a fresh destination | Expected exit 2, `invalid choice`, no destination created; covered by the real-command test and separate checks |
| Historical `git show 4e4ff16:docs/routing.example.json` versus frozen fixture | Byte-identical; fixture unchanged |
| Entry and final `check_dispatch.py routing tests/fixtures/routing-schema1.json` | `cmp` exit 0 |
| Entry and final Codex and Claude Code renders | `diff -r` exit 0 for all six profiles per adapter; both snapshots rendered at this checkout root |
| Entry and final global block | Diff shows only the adapter list; removing exactly the three additions reproduces entry bytes |
| `rg -n agy validators/ adapters/render_bootstrap.py` | Exit 1, no matches |
| `rg -n -F` with every adapter model ID, excluding only section 11's paths | Exit 1, no matches; includes new READMEs and ADR-0005 |
| Adapter readback against section 5 JSON blocks | Exact match for all nine capability values; identical CLI/effort/provides/subagents declarations |
| Preserved example entries | Original first three rules, default and implementation/investigation/interface/judgment profiles equal entry data; plans changes only why; critique changes as authorized |
| `git diff --check` and `git diff --cached --check` | Exit 0 |
| Scope readback against entry, including index and working tree | Only section 4 paths; no validators, renderer, original adapters, fixtures, consumers, configuration or TC-0006 files changed |

Failing-before evidence:

- TC-0007.1, before adding adapter files or navigation:
  `unittest discover -s tests -p test_adapter_facts.py -v` ran 8 tests and
  failed 5 subcases: missing siblings and missing global pointers.
  `test_check_dispatch.py` ran 21 tests and failed 15 subcases: the three
  schema 1, schema 2 and resolution tests refused missing adapters. After
  implementation both focused files and the full suite passed.
- TC-0007.2, before changing the example: `test_routing_resolution.py`
  ran 17 tests and failed exactly `test_schema2_golden_table` and
  `test_schema2_command_golden_table`. After implementation all 17 passed.
  The historical schema 1 tests remained green throughout.

Mutation proof, one committed file at a time. Each mutation exited 1 in the
named focused test run, was restored with `git checkout -- <file>`, and was
followed by a passing 219-test full suite (one optional skip). The completed
sequence ran with the other test files held stable.

| Mutation | Test rejecting it |
| --- | --- |
| Add `high` to agy efforts | `test_agy_siblings_share_cli_without_effort_or_subagent_rendering` |
| Change one Orchestrator tier ID | `test_agy_siblings_share_cli_without_effort_or_subagent_rendering` |
| Set agy subagents to the valid README template object of section 11 | Both `test_agy_siblings_share_cli_without_effort_or_subagent_rendering` and `test_agy_siblings_are_not_subagent_render_choices` |
| Remove agy-claude from the global list | `test_global_block_names_every_agy_sibling` |
| Set docs candidate capability to standard | Both schema 2 golden tests, deep and light floors |
| Drop second-opinion rule capability | Both schema 2 golden tests, standard and light floors |
| Route critique back to claude-code | Both schema 2 golden tests, all three floors |

### Engineering notes

EB-01/05/06: this is adapter data plus documentation and tests; no runtime
code, schema change or dependency was needed. EB-02/03/07: tests exercise
actual dispatch stdout and rejection messages, library resolution and both
golden tables. Unknown adapters retain the refusal protocol. EB-04/08:
readback confirms one global block, the pin gate, `--mode plan` for read
roles, full IDs and no `--effort`; no owner configuration was accessed or
changed. A conceptual setup readback is not a fresh agy session test.

No material amendment was needed. The section 18 decisions stand. No
subagent was launched by this Build; no issue, PR, push or merge was made.

### Real `agy` checks

Orchestrator-supplied evidence, run on 2026-12-03 at 15:25 BRT on the
owner's machine with agy 1.5.23, from a temporary directory outside the
repository. Source: `/tmp/tecbot-wave1/agy-real-results.txt`, read by the
Build for this correction round. The Build did not execute these commands.
The transcript below preserves the supplied commands, exits and output;
only the personal home prefix in path listings is shortened to `~`.
`$STATE` denotes the orchestrator's temporary evidence directory.

All seven distinct capability-map IDs appear in `agy models` and each
print run exited 0 with `"status":"SUCCESS"` on attempt 1; no retry was
needed. The before/after comparison lists the new runtime paths. Cleanup
matched exactly the seven returned conversation IDs, first with `--dry-run`
and then `--yes`: both exited 0; deletion reclaimed 3.6 MB. The final
comparison shows seven brain directories, one implicit protobuf and one CLI
log left in place, as section 11 requires. Existing files such as
`history.jsonl` may also have grown; path listings do not measure that.
The source does not state exit codes for the two `comm` commands or include
the preceding `find` command output; no additional exits are inferred.

```text
$ agy --version
1.5.23
exit=0
$ agy models
exit=0
Fetching available models...
gemini-4-neon-high	Gemini 4 Neon (High)
gemini-4-neon-xhigh	Gemini 4 Neon (XHigh)
gemini-4-neon-medium	Gemini 4 Neon (Medium)
gemini-4-neon-low	Gemini 4 Neon (Low)
gemini-4-carbon-medium	Gemini 4 Carbon (Medium)
gemini-4-carbon-high	Gemini 4 Carbon (High)
gemini-4-carbon-low	Gemini 4 Carbon (Low)
gemini-4-hydrogen-high	Gemini 4 Hydrogen (High)
gemini-4-hydrogen-xhigh	Gemini 4 Hydrogen (XHigh)
gemini-4-hydrogen-medium	Gemini 4 Hydrogen (Medium)
gemini-4-hydrogen-low	Gemini 4 Hydrogen (Low)
gemini-pro-orchestrator-neon	Orchestrator (Neon)
gemini-pro-orchestrator	Orchestrator (Carbon)
gemini-pro-orchestrator-argon	Orchestrator (Argon)
claude-opus-5-5-low	Claude Opus 5.5 (Low)
claude-opus-5-5-medium	Claude Opus 5.5 (Medium)
claude-opus-5-5-high	Claude Opus 5.5 (High)
claude-sonnet-5-5-low	Claude Sonnet 5.5 (Low)
claude-sonnet-5-5-medium	Claude Sonnet 5.5 (Medium)
claude-sonnet-5-5-high	Claude Sonnet 5.5 (High)
model-list claude-opus-5-5-high: present
$ agy -p "Reply with exactly: OK" --model claude-opus-5-5-high --mode plan --output-format json --print-timeout 180s --log-file $STATE/claude-opus-5-5-high.log  (attempt 1)
exit=0
{"conversation_id":"a2e6302c-ddd7-4e96-a99e-f91341d54969","status":"SUCCESS","response":"OK\n","duration_seconds":1.972451,"num_turns":1,"usage":{"input_tokens":9880,"output_tokens":4,"thinking_tokens":0,"cache_read_tokens":8689,"total_tokens":9884}}

model-list claude-sonnet-5-5-medium: present
$ agy -p "Reply with exactly: OK" --model claude-sonnet-5-5-medium --mode plan --output-format json --print-timeout 180s --log-file $STATE/claude-sonnet-5-5-medium.log  (attempt 1)
exit=0
{"conversation_id":"78a73654-ed93-40ac-9d7a-b195a62a9fe3","status":"SUCCESS","response":"OK\n","duration_seconds":1.6928480000000001,"num_turns":1,"usage":{"input_tokens":9887,"output_tokens":4,"thinking_tokens":0,"cache_read_tokens":8689,"total_tokens":9891}}

model-list claude-sonnet-5-5-low: present
$ agy -p "Reply with exactly: OK" --model claude-sonnet-5-5-low --mode plan --output-format json --print-timeout 180s --log-file $STATE/claude-sonnet-5-5-low.log  (attempt 1)
exit=0
{"conversation_id":"586a3fc2-6455-424b-a68e-af963dc5e1dc","status":"SUCCESS","response":"OK\n","duration_seconds":1.5408650000000002,"num_turns":1,"usage":{"input_tokens":9884,"output_tokens":4,"thinking_tokens":0,"cache_read_tokens":8689,"total_tokens":9888}}

model-list gemini-pro-orchestrator-neon: present
$ agy -p "Reply with exactly: OK" --model gemini-pro-orchestrator-neon --mode plan --output-format json --print-timeout 180s --log-file $STATE/gemini-pro-orchestrator-neon.log  (attempt 1)
exit=0
{"conversation_id":"de7b7263-e714-4d80-8208-92fc079074f5","status":"SUCCESS","response":"OK\n","duration_seconds":10.668625,"num_turns":1,"usage":{"input_tokens":13145,"output_tokens":247,"thinking_tokens":245,"cache_read_tokens":0,"total_tokens":13392}}

model-list gemini-4-neon-high: present
$ agy -p "Reply with exactly: OK" --model gemini-4-neon-high --mode plan --output-format json --print-timeout 180s --log-file $STATE/gemini-4-neon-high.log  (attempt 1)
exit=0
{"conversation_id":"092e1537-d05f-41bf-b01a-cc4e000340ea","status":"SUCCESS","response":"OK\n","duration_seconds":14.126127,"num_turns":1,"usage":{"input_tokens":12191,"output_tokens":766,"thinking_tokens":764,"cache_read_tokens":0,"total_tokens":12957}}

model-list gemini-4-hydrogen-medium: present
$ agy -p "Reply with exactly: OK" --model gemini-4-hydrogen-medium --mode plan --output-format json --print-timeout 180s --log-file $STATE/gemini-4-hydrogen-medium.log  (attempt 1)
exit=0
{"conversation_id":"8b611203-7b38-4c36-ac8c-47c08ffd08ad","status":"SUCCESS","response":"OK\n","duration_seconds":1.8148360000000001,"num_turns":1,"usage":{"input_tokens":12899,"output_tokens":58,"thinking_tokens":56,"cache_read_tokens":0,"total_tokens":12957}}

model-list gemini-4-hydrogen-low: present
$ agy -p "Reply with exactly: OK" --model gemini-4-hydrogen-low --mode plan --output-format json --print-timeout 180s --log-file $STATE/gemini-4-hydrogen-low.log  (attempt 1)
exit=0
{"conversation_id":"291793f8-0386-48fd-9e92-3178b742de53","status":"SUCCESS","response":"OK\n","duration_seconds":1.835933,"num_turns":1,"usage":{"input_tokens":12903,"output_tokens":47,"thinking_tokens":45,"cache_read_tokens":0,"total_tokens":12950}}

$ comm -13 before after
~/.gemini/antigravity-cli/annotations/de7b7263-e714-4d80-8208-92fc079074f5.pbtxt
~/.gemini/antigravity-cli/brain/092e1537-d05f-41bf-b01a-cc4e000340ea
~/.gemini/antigravity-cli/brain/291793f8-0386-48fd-9e92-3178b742de53
~/.gemini/antigravity-cli/brain/586a3fc2-6455-424b-a68e-af963dc5e1dc
~/.gemini/antigravity-cli/brain/78a73654-ed93-40ac-9d7a-b195a62a9fe3
~/.gemini/antigravity-cli/brain/8b611203-7b38-4c36-ac8c-47c08ffd08ad
~/.gemini/antigravity-cli/brain/a2e6302c-ddd7-4e96-a99e-f91341d54969
~/.gemini/antigravity-cli/brain/de7b7263-e714-4d80-8208-92fc079074f5
~/.gemini/antigravity-cli/conversations/092e1537-d05f-41bf-b01a-cc4e000340ea.db
~/.gemini/antigravity-cli/conversations/291793f8-0386-48fd-9e92-3178b742de53.db
~/.gemini/antigravity-cli/conversations/586a3fc2-6455-424b-a68e-af963dc5e1dc.db
~/.gemini/antigravity-cli/conversations/586a3fc2-6455-424b-a68e-af963dc5e1dc.pb
~/.gemini/antigravity-cli/conversations/78a73654-ed93-40ac-9d7a-b195a62a9fe3.db
~/.gemini/antigravity-cli/conversations/78a73654-ed93-40ac-9d7a-b195a62a9fe3.pb
~/.gemini/antigravity-cli/conversations/8b611203-7b38-4c36-ac8c-47c08ffd08ad.db
~/.gemini/antigravity-cli/conversations/8b611203-7b38-4c36-ac8c-47c08ffd08ad.pb
~/.gemini/antigravity-cli/conversations/a2e6302c-ddd7-4e96-a99e-f91341d54969.db
~/.gemini/antigravity-cli/conversations/a2e6302c-ddd7-4e96-a99e-f91341d54969.pb
~/.gemini/antigravity-cli/conversations/de7b7263-e714-4d80-8208-92fc079074f5.db
~/.gemini/antigravity-cli/conversations/de7b7263-e714-4d80-8208-92fc079074f5.pb
~/.gemini/antigravity-cli/implicit/879401c8-71b9-4885-b8f7-9cf75ed7fb2c.pb
~/.gemini/antigravity-cli/log/cli-20261203_152507.log
~/.gemini/antigravity-cli/presence/092e1537-d05f-41bf-b01a-cc4e000340ea.lock
~/.gemini/antigravity-cli/presence/291793f8-0386-48fd-9e92-3178b742de53.lock
~/.gemini/antigravity-cli/presence/586a3fc2-6455-424b-a68e-af963dc5e1dc.lock
~/.gemini/antigravity-cli/presence/78a73654-ed93-40ac-9d7a-b195a62a9fe3.lock
~/.gemini/antigravity-cli/presence/8b611203-7b38-4c36-ac8c-47c08ffd08ad.lock
~/.gemini/antigravity-cli/presence/a2e6302c-ddd7-4e96-a99e-f91341d54969.lock
~/.gemini/antigravity-cli/presence/de7b7263-e714-4d80-8208-92fc079074f5.lock
conversation ids: a2e6302c-ddd7-4e96-a99e-f91341d54969 78a73654-ed93-40ac-9d7a-b195a62a9fe3 586a3fc2-6455-424b-a68e-af963dc5e1dc de7b7263-e714-4d80-8208-92fc079074f5 092e1537-d05f-41bf-b01a-cc4e000340ea 8b611203-7b38-4c36-ac8c-47c08ffd08ad 291793f8-0386-48fd-9e92-3178b742de53
$ agy conversations clean --dry-run a2e6302c-ddd7-4e96-a99e-f91341d54969 78a73654-ed93-40ac-9d7a-b195a62a9fe3 586a3fc2-6455-424b-a68e-af963dc5e1dc de7b7263-e714-4d80-8208-92fc079074f5 092e1537-d05f-41bf-b01a-cc4e000340ea 8b611203-7b38-4c36-ac8c-47c08ffd08ad 291793f8-0386-48fd-9e92-3178b742de53
Matched 7 conversation(s) to delete (3.6 MB on disk):
  ID                                    SIZE      MODIFIED    ROLE  TITLE
  8b611203-7b38-4c36-ac8c-47c08ffd08ad  572.4 KB  2026-12-03  main  /plan Reply with exactly: OK
  de7b7263-e714-4d80-8208-92fc079074f5  559.8 KB  2026-12-03  main  /plan Reply with exactly: OK
  78a73654-ed93-40ac-9d7a-b195a62a9fe3  513.5 KB  2026-12-03  main  /plan Reply with exactly: OK
  586a3fc2-6455-424b-a68e-af963dc5e1dc  513.4 KB  2026-12-03  main  /plan Reply with exactly: OK
  a2e6302c-ddd7-4e96-a99e-f91341d54969  513.4 KB  2026-12-03  main  /plan Reply with exactly: OK
  092e1537-d05f-41bf-b01a-cc4e000340ea  512.0 KB  2026-12-03  main  /plan Reply with exactly: OK
  291793f8-0386-48fd-9e92-3178b742de53  512.0 KB  2026-12-03  main  /plan Reply with exactly: OK

Dry run only; no changes made.
exit=0
$ agy conversations clean --yes a2e6302c-ddd7-4e96-a99e-f91341d54969 78a73654-ed93-40ac-9d7a-b195a62a9fe3 586a3fc2-6455-424b-a68e-af963dc5e1dc de7b7263-e714-4d80-8208-92fc079074f5 092e1537-d05f-41bf-b01a-cc4e000340ea 8b611203-7b38-4c36-ac8c-47c08ffd08ad 291793f8-0386-48fd-9e92-3178b742de53
Matched 7 conversation(s) to delete (3.6 MB on disk):
  ID                                    SIZE      MODIFIED    ROLE  TITLE
  8b611203-7b38-4c36-ac8c-47c08ffd08ad  572.4 KB  2026-12-03  main  /plan Reply with exactly: OK
  de7b7263-e714-4d80-8208-92fc079074f5  559.8 KB  2026-12-03  main  /plan Reply with exactly: OK
  78a73654-ed93-40ac-9d7a-b195a62a9fe3  513.5 KB  2026-12-03  main  /plan Reply with exactly: OK
  586a3fc2-6455-424b-a68e-af963dc5e1dc  513.4 KB  2026-12-03  main  /plan Reply with exactly: OK
  a2e6302c-ddd7-4e96-a99e-f91341d54969  513.4 KB  2026-12-03  main  /plan Reply with exactly: OK
  092e1537-d05f-41bf-b01a-cc4e000340ea  512.0 KB  2026-12-03  main  /plan Reply with exactly: OK
  291793f8-0386-48fd-9e92-3178b742de53  512.0 KB  2026-12-03  main  /plan Reply with exactly: OK
Deleted 7 conversation(s), reclaimed 3.6 MB.
exit=0
$ comm -13 before cleaned
~/.gemini/antigravity-cli/brain/092e1537-d05f-41bf-b01a-cc4e000340ea
~/.gemini/antigravity-cli/brain/291793f8-0386-48fd-9e92-3178b742de53
~/.gemini/antigravity-cli/brain/586a3fc2-6455-424b-a68e-af963dc5e1dc
~/.gemini/antigravity-cli/brain/78a73654-ed93-40ac-9d7a-b195a62a9fe3
~/.gemini/antigravity-cli/brain/8b611203-7b38-4c36-ac8c-47c08ffd08ad
~/.gemini/antigravity-cli/brain/a2e6302c-ddd7-4e96-a99e-f91341d54969
~/.gemini/antigravity-cli/brain/de7b7263-e714-4d80-8208-92fc079074f5
~/.gemini/antigravity-cli/implicit/879401c8-71b9-4885-b8f7-9cf75ed7fb2c.pb
~/.gemini/antigravity-cli/log/cli-20261203_152507.log
```

### Remaining limitations

- Real agy checks passed in the supplied orchestrator evidence. Round 1
  different-vendor critique returned `PASS WITH FIXES`; findings 1-9 are
  applied in this correction round. Final orchestrator readback and
  acceptance remain pending, so the all-applicable-checks box stays open.
- Runtime model identity provenance below is limited by what this Build
  harness exposed; the orchestrator should add its dispatch identifier and
  effective full model ID from its launch record before acceptance.
- PyYAML is optional and absent. No dependency was installed to remove the
  existing skip. Standard-library verification passed.
- This Build does not establish backend adoption, browser behavior, subagent
  installation, fresh-session rule compliance or later consumer reuse.

Follow-ups for the orchestrator to open as issues once the owner approves,
each assigned to `faelplg`, carrying exactly one matching type label, added
to `lab.fael.tech` and kept current there:

- Owner routing migration in faelplg/dotfiles to the agy adapters.
- Living pages in faelplg/design-systems for the adapters and ADR-0005.
- Critique observation 10: correct ADR-0004's stale "Build awaiting
  acceptance" status for TC-0005 in a separate small documentation change.
  Its status line remains untouched here; TC-0007 allows only the header
  pointer to ADR-0005.
- `feat(adapters): render Radiant subagents for agy`: verify a file-defined
  path and per-agent model before adding a template or renderer support.
- Probe agy browser tool effects before declaring any provides term.
- Demerzel launch support in faelplg/demerzel#60 or its own consumer issue;
  dispatch integration remains faelplg/demerzel#61.

The later PR belongs to the orchestrator: assignee `faelplg`, one `feat`
type label and `Closes #29` in its description.

### Learn Back candidate

The existing adapter extension point serves multiple model families through
one CLI without code changes. ADR-0005 and routing.md capture the responsible
structural decision. This is verified locally, not evidence of consumer
reuse or a reason for a constitutional amendment.

### Provenance

- Build round, units TC-0007.1-.3: role `radiant-dev` responsibility in this
  Codex session; requested capability `standard`; system model identity
  `GPT-6`. A more specific full runtime model ID, dispatch identifier,
  per-round token counters and duration were not exposed to this session;
  none is inferred from the Codex adapter mapping. State: offline Build
  `DONE` for the authorized Build, contract `VERIFY` pending orchestrator
  acceptance. This corrects the original return's misuse of `HOLD` for
  planned acceptance steps.
- Procedure: `skills/radiant-cycle/SKILL.md` v0.1.6, as committed at entry
  `51304981b39c79830995a6d9c283ebaf54a80b1f`; contract template v0.4;
  conventional-commits skill applied for local commits.
- Independent critique round 1, launched by the orchestrator: role
  `radiant-verifier`, capability `deep`, harness `agy-claude`, agy 1.5.23,
  full model ID `claude-opus-5-5-high`; interactive command
  `agy --model claude-opus-5-5-high --mode plan`. Source:
  `/tmp/tecbot-wave1/build7-crit1.txt` and the orchestrator's fix brief.
  Verdict: `PASS WITH FIXES`. Findings 1-9 applied; observation 10 remains
  a follow-up. The author did not launch or perform the critique.
- Independent critique round 2, launched by the orchestrator: role
  `radiant-verifier`, capability `deep`, harness `agy`, full model ID
  `gemini-4-neon-high`; command
  `agy --model gemini-4-neon-high --mode plan`. This harness was used because
  agy-claude hit its quota; the verifier's vendor still differs from the
  Codex Build's. Source: `/tmp/tecbot-wave1/build7-crit2.txt` and the owner's
  round 2 correction request. Verdict: `PASS WITH FIXES`, with one nit:
  the missing closing backtick after `agy*` in section 7, now fixed.
- Correction round on 2026-12-03: `radiant-dev` responsibility in the same
  Codex session, requested capability `standard`, system model identity
  `GPT-6`; full runtime identifier and usage counters remain unavailable.
  Authorization: `/tmp/tecbot-wave1/fix-build-tc0007.md`. After corrections,
  repository, contract, dispatch units/routing, whitespace and model-ID gates
  passed; the full suite passed 219 tests with the same optional PyYAML skip,
  and the focused golden suite passed 17 tests. A targeted check also passed
  with an additional discovered adapter. All seven distinct adapter model
  IDs were matched to the supplied live transcript, which was checked
  against the persisted copy (only the home-path prefix shortened).
  Final acceptance remains with the orchestrator.


# 17. Completion rule

> **Do not declare DONE because the code looks right. Declare DONE only when the observable criteria, the applicable engineering and the verification evidence converge.**

# 18. Owner decisions

Source of entries 1 to 6: the owner's message in chat of 2026-12-03 at
14:53 BRT, answering the six questions of section 5. Each entry is the
recommended option (A) of the question with the same number, quoted in the
owner's Portuguese with a faithful English translation. These answers do not
authorize the Build; Build authorization and activation are recorded
separately when the owner gives them.

Source of the confirmations in entries 2 and 5: the owner's later message in
chat of 2026-12-03 at 14:57 BRT, quoted verbatim: "Confirmo: no 2A o effort
fica vazio e o id do modelo cobre o aceite, e no 5A o template de agente sai
do #29 e vai pra uma issue nova" ("I confirm: under 2A the effort is left
empty and the model id covers the acceptance, and under 5A the agent
template leaves #29 and goes to a new issue."). It confirms the (A) reading
of #29's acceptance line asked by question 2 and the narrowing of #29's
stated scope asked by question 5; neither confirmation is pending.

1. **`2026-12-03`:** How `agy` serves more than one model per capability:
   option (A). "três adapters com a mesma CLI" ("three adapters with the
   same CLI.") **Contract impact:** the three `adapters/agy*/` directories
   of section 4 and unit TC-0007.1, the adapter data shape of section 5 with
   `cli: agy` in each `provides.json`, three entries in the global block's
   adapter list, and the `agy-claude` and `agy-orchestrator` rows of the
   example golden table of section 11; no validator, resolver, renderer or
   schema change.
2. **`2026-12-03`:** How effort is expressed for `agy`, and how #29's
   acceptance reads: option (A). "id completo fixa o esforço" ("the full id
   fixes the effort.") **Contract impact:** each `agy*` `capabilities.json`
   holds full listed IDs and each `provides.json` has `efforts: []`
   (section 5); schema 2 refuses an effort on an `agy*` candidate. This
   answer confirms the (A) reading of #29's acceptance line that question 2
   asked the owner to confirm: a rule naming `agy` resolves to a full listed
   model ID whose name fixes the effort, the resolved `effort` is `None`,
   and no `--effort` is passed; the `resolve` item of section 7 and the
   first criterion of section 12 test that reading. The owner confirmed
   this reading at 14:57 BRT, in the words quoted above: "no 2A o
   effort fica vazio e o id do modelo cobre o aceite" ("under 2A the
   effort is left empty and the model id covers the acceptance").
3. **`2026-12-03`:** The names of the adapters: option (A).
   "agy, agy-claude, agy-orchestrator" (the three adapter names, as
   written.) **Contract impact:** the adapter paths of section 4 and unit TC-0007.1,
   the harness names of the example rules of section 5 and of the golden
   table of section 11; the issue's acceptance rule `{"harness": "agy"}`
   names the Gemini 4 adapter.
4. **`2026-12-03`:** The capability map values that the owner routing does
   not name: option (A). "valores como propostos" ("values as proposed.")
   **Contract impact:** the three `capabilities.json` contents of the data
   shape in section 5 stand as written, including `agy:light`,
   `agy-claude:standard`, `agy-claude:light` and the Orchestrator at every
   tier.
5. **`2026-12-03`:** Subagents for `agy`, and the scope of #29: option (A).
   "sem subagentes agora, issue depois" ("no subagents for now, a follow-up
   issue later.") **Contract impact:** this answer is the owner's explicit
   yes to narrowing #29's stated scope: no agent template in
   `adapters/agy/` and `subagents: null` now (output 1 of section 5), so
   `adapters/render_bootstrap.py` stays read-only and refuses
   `--adapter agy*` (sections 7 and 11); the template and subagent rendering
   move to the follow-up issue "feat(adapters): render Radiant subagents
   for agy", which the orchestrator opens, not the Build (section 16).
   The owner confirmed this narrowing at 14:57 BRT, in the words
   quoted above: "no 5A o template de agente sai do #29 e vai pra uma
   issue nova" ("under 5A the agent template leaves #29 and goes to a
   new issue").
6. **`2026-12-03`:** ADR: option (A). "escreve o ADR-0005" ("write
   ADR-0005.") **Contract impact:** the ADR-0005 path and the ADR-0004 header
   line of section 4 and unit TC-0007.3, output 4 of section 5, and the
   `adr` practice of section 8, evidenced by ADR-0005.
