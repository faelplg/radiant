# Radiant Task Contract - Radiant - Demerzel synergy / agy subagent rendering

**Contract ID:** `TC-0008`\
**Template version:** `0.4`\
**Project:** `radiant`\
**Iteration:** `Demerzel synergy milestone, issue #82`\
**Status:** `VERIFY` - Build DONE; post-fix verifier confirmation passed; owner acceptance pending\
**Owner:** `Fael (human); Build by an authorized agent`\
**Risk tier:** `2` - outcome 1 of section 5 adds the first agent template and subagent object for a shared-CLI adapter, files users load into every `agy` session, and its probe may write the owner's global `agy` configuration under question 1 (B); outcome 2, the one the planning probes point to, changes documentation only\
**Capability:** `default`\
**Engineering Baseline:** `Radiant Engineering Baseline v0.1`\
**Engineering Profile:** `none`\
**Entry commit:** `7097ed577d993ac3f1605d10de4000d46d35e532`; the planning baseline is `c47ea03598665968f6828da6719fbe12319565f9`\
**Tracking:** [issue #82](https://github.com/faelplg/radiant/issues/82) (milestone Demerzel synergy, due 2026-12-11), the follow-up of [#29](https://github.com/faelplg/radiant/issues/29) split out by owner decision 5A of [TC-0007 section 18](TC-0007-agy-adapter.md#18-owner-decisions); related [ADR-0005](../adrs/ADR-0005-adapters-sharing-a-harness-cli.md), [#64](https://github.com/faelplg/radiant/issues/64) (vendor rules, out of scope), [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60) and [faelplg/demerzel#61](https://github.com/faelplg/demerzel/issues/61) (consumer follow-ups, out of scope)

Routing: the Build runs as `radiant-dev` at `standard`, the build tier, on
the Codex harness. The real `agy` probe of unit TC-0008.1 is run by the
orchestrator in its own session on the owner's machine, never by Codex. The
independent critique runs as `radiant-verifier` at `deep`, on a model from a
vendor different from the Build's, as section 11 defines. Dispatch follows
ADR-0002 as corrected: the orchestrator dispatches directly through herdr
today, and through Demerzel only after faelplg/demerzel#61. Model IDs appear
only in the probe provenance lines of section 3, the TC-0008.1 probe
evidence in section 16 and the provenance lines in section 16, as
[radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance)
and TC-0005 allow; elsewhere this contract writes `<adapter>:<capability>`,
for example `agy:light`, for the model an adapter maps that capability to.
The tier names `flash_lite`, `flash`, `pro` and `inherit` are values of the
`agy` custom agent format, not model IDs.

Activation: the owner's answers to all seven questions of section 18 are
recorded on 2026-12-03 at 19:10 BRT. The owner agreed that the Build starts
after the plan merged (PR #84, merge commit `7097ed5`); that decision was
relayed to the orchestrator on 2026-12-03 at 19:20 BRT. The owner's own
words authorizing the Build are not recorded here, only that relay. The
orchestrator recorded the real entry commit above. Unit TC-0008.1 ran next
and selected an outcome, recorded in section 16 in the next step.

## 1. Objective

> **Issue #82 is settled with evidence: a re-run of the section 3 probes against the installed `agy` CLI decides whether a file-defined subagent path loads and whether each subagent runs on the full model ID its adapter maps its capability to; if both hold, `render_bootstrap.py --adapter agy` renders the six Radiant profiles with the model of each capability; if either does not, every `agy*` adapter keeps `subagents: null`, the renderer keeps refusing `--adapter agy*`, and the reason is recorded where an operator reads it; in both outcomes the `codex` and `claude-code` renders and the global block stay byte for byte as they are at the entry commit.**

## 2. Why this task exists

**Source plan/spec:**

- [Issue #82](https://github.com/faelplg/radiant/issues/82): scope and
  acceptance. Its scope is conditional: "Verify, with agy on the owner's
  machine, a file-defined subagent path that agy loads, and that each
  subagent runs on its own model (per-agent model)"; "Only if both hold"
  add the template, the `subagents` object, the renderer support and tests;
  "If either does not hold: record the finding, keep `subagents: null`, and
  close this issue with the evidence". Its acceptance: "The probe evidence
  is recorded in a Task Contract"; "`render_bootstrap.py --adapter agy`
  renders the six Radiant profiles with the model of each capability, or
  keeps refusing with the recorded reason"; the suite and the repository
  check pass; "the `codex` and `claude-code` renders stay byte for byte
  unchanged".
- [TC-0007](TC-0007-agy-adapter.md): section 3 recorded that `agy agents`
  listed nothing and `--agent` refused a workspace agent, that the built-in
  `migrate-agent-settings` skill documents subagents only in a global plugin
  and drops `model`, and that "no file-defined subagent path was verified";
  section 5 question 5 (B) described the plugin rendering this issue would
  need; section 18 entry 5 moved it here.
- [ADR-0005](../adrs/ADR-0005-adapters-sharing-a-harness-cli.md): "File-defined
  subagents with a per-agent model have no verified installation path";
  "rendering waits for a separate subagent follow-up".
- [radiant-delegation](../../skills/radiant-delegation/SKILL.md): "Each
  adapter maps the three capabilities to full model IDs"; rule 5 runs a role
  in the orchestrator's session when the harness does not allow the
  requested capability; the provenance line records the "full model ID
  resolved by the adapter".
- [radiant-cycle](../../skills/radiant-cycle/SKILL.md#plan-and-frame):
  "probe the effect of each command and flag it uses, not just their
  presence in the help text". Section 3 records those probes.

**Hypothesis or risk reduced:**

- Today a capability override on `agy` runs in the orchestrator's session,
  because no Radiant profile exists as an `agy` subagent. If `agy` can load
  a file-defined subagent that runs on the full ID of its capability, the
  six profiles can be rendered like the Codex and Claude Code ones, and
  delegation on `agy` keeps the model-per-capability property.
- What would refute it: the custom agent format cannot name the capability's
  full ID, or names it but runs another model. The planning probes of
  section 3 already show the first: the `model` field takes only
  `flash_lite`, `flash`, `pro` or `inherit`, and a full ID makes the loader
  skip the agent. Under Gemini parents, `inherit` ran on the parent's model
  and the three other tiers on models `agy models` does not list. Unit
  TC-0008.1 re-runs the decisive probes at activation, because the CLI
  updates itself.

## 3. Inputs

The agent may assume as input:

- the documents in section 2, [routing](../routing.md#adapter-facts),
  [integration](../integration.md), [capabilities](../capabilities.md),
  [ADR-0004](../adrs/ADR-0004-routing-policy-and-resolution.md) and the
  [verification](../verification.md) and [delivery flow](../delivery-flow.md)
  documents;
- `adapters/render_bootstrap.py`, `validators/adapter_facts.py`,
  `validators/dispatch_formats.py`, the `codex` and `claude-code` adapters
  and templates, `skills/radiant-delegation/agents.json`,
  `tests/test_integration.py` and `tests/test_adapter_facts.py`, as the
  shapes and test style to follow;
- the probe record below and the record of unit TC-0008.1, as the only
  source of `agy` facts;
- the owner's answers to the questions of section 18.

The owner's `~/.config/radiant/routing.json` is not an input: it lives in
faelplg/dotfiles and is out of scope. Planning did not read it.

Do not infer missing inputs that would materially change the solution.

### Baseline: the `agy` custom agent format on the owner's machine

Probed on 2026-12-03 between 17:55 and 18:15 BRT with `agy` 1.5.23 (the
version TC-0007 probed), in scratch directories outside the repository,
written `<scratch>` below. Only read-only commands and short print-mode runs
with `--mode plan` were used. Nothing was written, installed or enabled under
`~/.gemini/config/`; its path listing to depth 3 was identical before and
after. No `agy plugin install`, `uninstall`, `enable` or `disable` ran.

This record is the planning baseline and stays as written. At activation,
unit TC-0008.1 repeats the decisive probes and its record in section 16, not
this one, selects the outcome, whatever the `agy` version.

| Probe | Observed effect |
| --- | --- |
| `agy --version` | `1.5.23`, exit 0 |
| `agy models` | Exit 0; the same 20 rows as TC-0007 section 3, compared line by line; no row contains `tiered` or `flash` |
| `agy --help` | Besides the TC-0007 flags: `--add-dir` ("Add a directory to the workspace (repeatable)") and `--settings` ("Settings for this session only, never saved: a JSON object of settings.json keys, inline or as a file path"). No flag names a plugin or agents directory |
| `agy plugin --help` | Subcommands `list [--json]`, `import`, `install <target>`, `uninstall`, `enable`, `disable`, `validate [target] [--strict] [--json]`, `link`. No flag loads a plugin from a path for one session |
| `agy plugin validate --help` | "Checks a plugin the way the plugin loader reads it"; the target may be "a plugin directory"; a fetched zip or repository "is only read: nothing in it is installed or run". For a local directory nothing is copied |
| `agy plugin list` | Exit 0; two official plugins, both with skills only. Planning installed nothing |
| `agy plugin validate` on `<scratch>/radiant-probe` (`plugin.json` plus `agents/*.md`, frontmatter `name`, `description`, `subagent: true`, `mainAgent: false`, `model`, `tools`) | Exit 1. An agent whose `model` is `agy:light`'s full ID, or an unknown value, is an error: `Invalid model tier <value>. The loader skips this agent`. Agents with `flash`, `pro` and `inherit` pass |
| The same validation over 24 `model` values | Exactly four accepted: `flash_lite`, `flash`, `pro`, `inherit`. Refused: Radiant capability names, Gemini family and variant names, every full listed ID tried (Gemini, Claude and the Orchestrator), the family IDs, and `claude`, `opus`, `sonnet`, `haiku` |
| `agy plugin validate` on a plugin with one agent per distinct ID of the three `agy*` maps, read from the files | Exit 1; all seven refused with `Invalid model tier <ID>. The loader skips this agent`; `components.agents` 0 |
| `agy agents` in a scratch Git workspace holding `.agents/agents/*.md`, with and without `mainAgent: true` | Exit 0, empty output; its `--log-file` shows no customization discovery, so the listing is not evidence of what loads |
| `agy -p ... --agent radiant-probe-main` in that workspace (`.agents/agents/radiant-probe-main.md`, `mainAgent: true`, `model: flash`) | After one transient `backend returned an empty conversation id` (exit 1), exit 0; the `init` event reports `"agent":"radiant-probe-main"`. The workspace agent path loads |
| `--agent radiant-probe-fullid`, the same file with `model` set to `agy:light`'s full ID | Exit 1: `unknown agent "radiant-probe-fullid" (available: radiant-probe-main)`. The loader skips it silently. This is a likely cause of TC-0007's `no custom agents are available`: its probe file carried a `model` field, whose value TC-0007 did not record |
| Parent session on `agy:light`'s ID asked to invoke the workspace subagent with `model: flash` | Exit 0; the subagent answered; its conversation transcript records one model, an unlisted Hydrogen "tiered" ID at `high` |
| The same with subagents `pro`, `inherit` and the full-ID agent | `pro` ran on an unlisted Hydrogen "tiered" ID at `xhigh`; `inherit` ran on the parent's model; the full-ID agent: `subagent "radiant-probe-id" not found or not allowed to be invoked` |
| Parent on `agy:deep`'s ID, subagents `flash` and `pro` | The same two unlisted Hydrogen IDs as under the `agy:light` parent: a tier does not follow the parent's model |
| Parent on `agy-claude:light`'s ID | Exit 3 twice: `RESOURCE_EXHAUSTED (code 429): Third-party quota reached`. The tier resolution under a Claude parent is unverified, and no Orchestrator parent was probed |
| A workspace with no agents, `--add-dir <scratch>/adddir` whose `.agents/agents/` holds a `mainAgent: true` agent | Exit 0 with `--agent` naming it: an added directory's `.agents/agents/` loads, with no write outside `<scratch>` |
| Parent invoking a `flash_lite` subagent defined only under `--add-dir` | Exit 0; the subagent ran on an unlisted Gemini 3.5 Flash Lite ID |
| `.agents/plugins.json` in a scratch workspace naming an in-workspace plugin, three JSON shapes | Each exit 1, `no custom agents are available`. None of the three shapes is the documented one: the built-in `agy-customizations` skill (`~/.gemini/antigravity-cli/builtin/skills/agy-customizations/docs/json_configs.md`) gives `{"entries": [{"path": "..."}]}`, each entry a directory scanned one level deep. Planning found that document after the runs, so this path stays unverified; it changes neither condition |
| `tools: [read_file]` in a main agent | The `init` event still listed the full default tool set; whether `tools` restricts a subagent, and which names it takes, is unverified |
| Global plugin `~/.gemini/config/plugins/<name>/agents/` | Not probed: it needs a global write (question 1). `agy plugin validate` applies the same tier check to a plugin's agents, so a full ID in a global plugin would be refused by the same loader |
| Documentation inside the binary | The 1.1.5 entry of `agy changelog`, shipped in 1.5.23, says the `model` option was "Added ... so an agent runs at a chosen model tier (such as `flash` or `pro`) when invoked as a subagent, defaulting to `inherit` (the parent's model)"; the embedded `run-workflow` skill lists `"inherit"`, `"flash_lite"`, `"flash"`, `"pro"` as "the agent's model tier"; the embedded `migrate-agent-settings` skill writes `~/.gemini/config/plugins/<plugin-name>/agents/<name>.md` and says "Drop `model` and `color`" |
| CLI runtime state | The runs left 44 new paths under `~/.gemini/antigravity-cli/`: 14 `brain/` directories, 18 `conversations/` files, 8 `presence/` locks, 2 `implicit/` files and 2 `log/` files. Planning did not clean them (question 7) |

#### Probe provenance

These lines record the exact model IDs the probes used and observed; they are
evidence of this planning session, like the provenance lines of a Completion
report. Transcript models were read only as the `"model"` fields of
`~/.gemini/antigravity-cli/brain/<conversation>/.system_generated/logs/transcript.jsonl`.

- Probe agents: `name`, `description`, `subagent: true`, `mainAgent`
  (`false`, or `true` for the `--agent` probes), `model`, `tools: [read_file]`,
  then an H1 with the name and the line `Reply with exactly: PROBE-<n>`.
  Full-ID probe value: `gemini-4-hydrogen-low` (`agy:light`).
- `agy plugin validate radiant-probe --json`: exit 1; two errors, verbatim:
  `model output error: invalid tool call error (invalid_args) Invalid model tier no-such-model-x. The loader skips this agent`
  and
  `model output error: invalid tool call error (invalid_args) Invalid model tier gemini-4-hydrogen-low. The loader skips this agent`;
  `components.agents` 3; `Error: validation failed: 2 errors, 0 warnings`.
- Tier sweep, `agy plugin validate radiant-tiers --json`: exit 1,
  `validation failed: 20 errors, 0 warnings`, `components.agents` 4.
  Accepted: `flash_lite`, `flash`, `pro`, `inherit`. Refused, each with
  `Invalid model tier <value>. The loader skips this agent`: `lite`, `fast`,
  `deep`, `standard`, `light`, `neon`, `hydrogen`, `carbon`, `argon`,
  `orchestrator`, `gemini-4-neon`, `gemini-4-neon-high`, `claude-opus-5-5`,
  `claude-opus-5-5-high`, `claude`, `opus`, `sonnet`, `haiku`,
  `gemini-pro-orchestrator-neon`, `gemini-4-hydrogen`.
- Map sweep, `agy plugin validate radiant-maps --json`: exit 1,
  `validation failed: 7 errors, 0 warnings`, `components.agents` 0; each of
  `gemini-4-neon-high`, `gemini-4-hydrogen-medium`, `gemini-4-hydrogen-low`,
  `claude-opus-5-5-high`, `claude-sonnet-5-5-medium`,
  `claude-sonnet-5-5-low` and `gemini-pro-orchestrator-neon` refused with
  `Invalid model tier <ID>. The loader skips this agent`.
- `agy -p "Reply with exactly: OK" --agent radiant-probe-main --model gemini-4-hydrogen-low --mode plan --print-timeout 120s`:
  `--output-format json` exit 1, `failed to start conversation: backend returned an empty conversation id`;
  retry with `--output-format stream-json` exit 0, `init.model`
  `gemini-4-hydrogen-low`, `init.agent` `radiant-probe-main`, result
  `SUCCESS`, conversation `0216a8ea-00d1-4e17-b26c-fe84ba36134e`.
- Same with `--agent radiant-probe-fullid` (`model: gemini-4-hydrogen-low`):
  exit 1, `unknown agent "radiant-probe-fullid" (available: radiant-probe-main)`.
- Parent `--model gemini-4-hydrogen-low`, `invoke_subagent` of
  `radiant-probe-tier` (`model: flash`): exit 0, response ending
  `PROBE-tier`; parent `c14f3c5f-6581-4317-8023-9b4735b5b5d4` transcript
  `gemini-4-hydrogen-low`; subagent `62e8b820-5b42-4129-8b10-0d9091a5e459`
  transcript `gemini-4-hydrogen-tiered-high`.
- Parent `--model gemini-4-hydrogen-low` (`41957ed2-9c7e-4748-a5ab-485a3833a62e`,
  transcript `gemini-4-hydrogen-low`): `radiant-probe-pro` (`model: pro`)
  `a9521bc0-3f39-4dc9-adc6-5996b35bc727` transcript
  `gemini-4-hydrogen-tiered-xhigh`; `radiant-probe-inherit`
  `b20ad2e1-6171-4811-aa4b-5362716d1c99` transcript `gemini-4-hydrogen-low`;
  `radiant-probe-id` (`model: gemini-4-hydrogen-low`): the parent reported
  `subagent "radiant-probe-id" not found or not allowed to be invoked`.
- Parent `--model gemini-4-neon-high` (`360fcfdf-1c85-4d00-b701-b9d156b0f3b2`):
  `flash` subagent `060c04f3-0245-4cdb-9aaa-3163ae0f91fd` transcript
  `gemini-4-hydrogen-tiered-high`; `pro` subagent
  `2262e2ef-f127-4691-9464-f437d3c0b5f6` transcript
  `gemini-4-hydrogen-tiered-xhigh`.
- Parent `--model claude-sonnet-5-5-low`: exit 3 twice,
  `RESOURCE_EXHAUSTED (code 429): Third-party quota reached. Please switch to Gemini models or upgrade your subscription to increase your limits. Resets in 48m20s.`
  (then `48m16s`); the first attempt left conversation
  `6157966e-bff0-44a5-a06b-1d3712af81d9` (transcript `created_at`
  `2026-12-03T21:04:18Z`, user request only), the second
  `9bf73d70-1d9a-4403-9078-3cdf0c179c3a` (`21:04:22Z`), status `ERROR`.
- `--add-dir <scratch>/adddir --agent radiant-probe-adddir --model gemini-4-hydrogen-low`
  from an empty Git workspace: exit 0, `SUCCESS`, conversation
  `463a6ffd-a7cd-4549-919c-f88a8e3c3fa2`.
- Parent `--model gemini-4-hydrogen-low` with the same `--add-dir`, invoking
  `radiant-probe-lite` (`model: flash_lite`): exit 0, response ending
  `PROBE-lite`; parent `8930a08f-03a4-40fb-b969-61b7a8091f7f`; subagent
  `dc544008-7a8f-430c-b3eb-f4ba3da11d7a` transcript `gemini-3.5-flash-lite`.
- `.agents/plugins.json` shapes `[{"path": "radiant-probe"}]`,
  `{"plugins": [{"path": "radiant-probe"}]}` and `["radiant-probe"]`: each
  exit 1, `unknown agent "radiant-plugmain" (no custom agents are available)`.
- New `brain/` directories, which name every conversation the planning runs
  created: `0216a8ea-00d1-4e17-b26c-fe84ba36134e`,
  `060c04f3-0245-4cdb-9aaa-3163ae0f91fd`,
  `2262e2ef-f127-4691-9464-f437d3c0b5f6`,
  `360fcfdf-1c85-4d00-b701-b9d156b0f3b2`,
  `41957ed2-9c7e-4748-a5ab-485a3833a62e`,
  `463a6ffd-a7cd-4549-919c-f88a8e3c3fa2`,
  `6157966e-bff0-44a5-a06b-1d3712af81d9`,
  `62e8b820-5b42-4129-8b10-0d9091a5e459`,
  `8930a08f-03a4-40fb-b969-61b7a8091f7f`,
  `9bf73d70-1d9a-4403-9078-3cdf0c179c3a`,
  `a9521bc0-3f39-4dc9-adc6-5996b35bc727`,
  `b20ad2e1-6171-4811-aa4b-5362716d1c99`,
  `c14f3c5f-6581-4317-8023-9b4735b5b5d4`,
  `dc544008-7a8f-430c-b3eb-f4ba3da11d7a`.

### Baseline: Radiant at the entry commit

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py` | `PASS: 78 documents; 629 local links.`, exit 0 |
| `python3 -m unittest discover -s tests` | `Ran 250 tests`, `OK (skipped=1)`, Python 3.13.14 |
| `python3 adapters/render_bootstrap.py --adapter agy --agents-dir <new path>` | Exit 2, `argument --adapter: invalid choice: 'agy' (choose from 'claude-code', 'codex')`; nothing created |
| Adapter facts | `adapters/agy*/provides.json`: `"subagents": null`; `adapters/claude-code/provides.json`: `{template: "agent.template.md", extension: ".md", read_access: "tools: Read, Grep, Glob, WebFetch, WebSearch\n"}`; `adapters/codex/provides.json`: `{template: "agent.template.toml", extension: ".toml", read_access: "sandbox_mode = \"read-only\"\n"}` |

What `adapters/render_bootstrap.py` does today, by line:

- `:88-90`: `--adapter` offers only adapters whose `subagents` is not
  `null`, so `agy`, `agy-claude` and `agy-orchestrator` are refused by
  argparse with exit 2.
- `:40-61` `render_agents`: reads the adapter's `subagents` object and its
  `template` file, then, for each of the six profiles of `agents.json`,
  replaces `{{NAME_JSON}}`, `{{DESCRIPTION_JSON}}`, `{{MODEL_JSON}}` (at
  `:52`, `models[agent["capability"]]`, the full ID from the adapter's
  `capabilities.json`), `{{INSTRUCTIONS_JSON}}`, `{{INSTRUCTIONS}}` and
  `{{ACCESS}}` (at `:55`, the adapter's `read_access` for `access: read`
  profiles, empty otherwise), and names each file `name + extension` (`:60`).
  It writes one file per profile and nothing else: no manifest such as a
  `plugin.json`.
- `:30-37` `instructions`: the body points to the role's section of the
  delegation skill by absolute path, so a render embeds the checkout's root.
- `:93`, `:99-104`: `--agents-dir` writes the files flat into the given
  directory through `write_exclusive` (`:64-78`), which refuses the whole run
  if any target exists, is a link or escapes the directory.

What validates the object: `validators/dispatch_formats.py:26-30` closes the
key set of `provides.json`; `:54-80` accepts `subagents` as `null` or
exactly `{template, extension, read_access}`, the template a file within the
adapter, the extension a dotted suffix and `read_access` text. There is no
key for write access, for a manifest or for a per-capability tier.

The six profiles (`skills/radiant-delegation/agents.json`): `radiant-research`
(`light`, read), `radiant-grill` (`deep`, read), `radiant-design`
(`standard`, write), `radiant-dev` (`standard`, write), `radiant-verifier`
(`deep`, write), `radiant-maintenance` (`standard`, write).

Tests that pin this today: `tests/test_adapter_facts.py:57-69` asserts
`subagents` `None` for each `agy*` adapter and `:71-81` asserts the exit 2
`invalid choice` refusal with no directory created;
`tests/test_integration.py:314` checks the global block and runs
`--adapter` for each adapter with non-null `subagents`, `:355` renders one
file per profile for each such adapter and asserts the capability's model in
each, `:389` asserts least privilege for the `claude-code` and `codex`
renders by name, and `:407` the refusal of existing or linked targets.

Statements that close with #82, whatever the outcome:
`adapters/agy/README.md:60-67` ("no file-defined subagent path with a
per-agent model was verified"; "Agent templates and rendering await a
separate issue"), `docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md:25-26`
and `:54-55` ("rendering waits for a separate subagent follow-up").

### What the probes mean for issue #82

1. **Condition 1, a file-defined path that `agy` loads, holds.** A
   workspace's `.agents/agents/<name>.md` and the same folder inside an
   `--add-dir` directory load, both as `--agent` and as invokable
   subagents. The `--add-dir` path needs no write outside a directory the
   user chooses. The global plugin path is unverified (question 1).
2. **Condition 2 holds only for a tier.** A subagent does run on a model of
   its own, chosen by its `model` field, but that field takes only
   `flash_lite`, `flash`, `pro` or `inherit`. A full ID, any of the seven
   distinct IDs in the three `agy*` maps among them, makes the loader skip
   the agent. `inherit` is not a model of its own: it ran on the parent's
   model. `flash_lite`, `flash` and `pro` each ran on a model that
   `agy models` does not list, the same under a Hydrogen and a Neon parent.
   Under a Claude or Orchestrator parent the tiers are unverified (the
   Claude run hit quota; no Orchestrator parent ran). Either way, no
   `agy-claude` or `agy-orchestrator` profile can name its own map's IDs,
   since the loader refuses all seven. Whether condition 2 holds therefore
   depends on what "per-agent model" must prove (question 3).
3. **Under the recommended reading, outcome 2 applies.** The six profiles
   cannot run on the full ID of their capability. The Build then records the
   finding and changes no adapter fact. Unit TC-0008.1 confirms this at
   activation before the Build starts.

## 4. Allowed scope

### Paths allowed to change

This list assumes the recommended answers of section 18. The outcome chosen
by unit TC-0008.1 narrows it further: the Build writes only the list of that
outcome, and a diff outside it is HOLD.

Outcome 2 (a condition does not hold), the outcome the planning probes point
to:

```text
adapters/agy/README.md
docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md
docs/plans/TC-0008-agy-subagents.md
```

Outcome 1 (both conditions hold), in addition to the three paths above:

```text
adapters/agy/agent.template.md
adapters/agy/provides.json
adapters/agy-claude/agent.template.md
adapters/agy-claude/provides.json
adapters/agy-claude/README.md
adapters/agy-orchestrator/agent.template.md
adapters/agy-orchestrator/provides.json
adapters/agy-orchestrator/README.md
templates/README.md
tests/test_adapter_facts.py
tests/test_integration.py
```

In outcome 2, `adapters/agy/README.md` changes only its "Subagents" section,
and ADR-0005 only its "Amendments" section (question 6). In outcome 1, a
sibling's three files change only if it joins under the sibling policy of
section 5; otherwise it stays as it is and keeps `subagents: null`.
`templates/README.md` changes only its sentence that harness configuration
templates live in the Codex and Claude Code adapters. In
`tests/test_adapter_facts.py` only the two `agy` tests of section 3 change,
for the adapters that gain the object.

New files are staged with `git add` before each full test run:
`tests/test_integration.py` copies the shared layers, and
`tests/test_repository.py` copies only `git ls-files`, as TC-0007 warned.

### Paths read-only

```text
adapters/render_bootstrap.py
adapters/codex/
adapters/claude-code/
adapters/global.template.md
adapters/agy/capabilities.json
adapters/agy-claude/capabilities.json
adapters/agy-orchestrator/capabilities.json
validators/
constitution/
skills/
engineering/
templates/ (every file except templates/README.md in outcome 1)
docs/routing.md
docs/routing.example.json
docs/adrs/ (every file except ADR-0005)
docs/history/
docs/plans/ (every file except this contract)
tests/ (every file except the two of outcome 1)
README.md
AGENTS.md
the owner's routing.json and dotfiles
the owner's agy configuration: ~/.gemini/GEMINI.md, ~/.gemini/config/ (plugins, skills, agents, MCP servers, config.json) and ~/.gemini/antigravity-cli/settings.json, except as question 1 (B) allows the orchestrator
Demerzel and every other consumer
```

`adapters/render_bootstrap.py` and `validators/` stay read-only under the
recommended answers: the renderer already writes one file per profile into
`--agents-dir`, which is the shape of question 4 (A), and TC-0005's property
is that a harness arrives as adapter files. A Build that needs to change
either one stops on HOLD; question 4 (B) would make the renderer writable,
and the orchestrator amends this list before activation.

### External systems allowed

- None for the Build. The orchestrator runs unit TC-0008.1 and the real
  checks of section 11 with `agy` on the owner's machine, and opens the
  Build PR through `gh` after the owner authorizes it.

### Network

`DENIED` for the Build. The orchestrator's `agy` runs of TC-0008.1 and
section 11 and the authorized push and PR are the only network use.

### Execution units

```yaml radiant-units
units:
  - id: TC-0008.1
    role: radiant-verifier
    requires: []
    objective: Run by the orchestrator in its own session on the owner's machine, never by Codex. Re-run the decisive agy probes of section 11 at activation, record them in section 16 with the agy version and date, and state which outcome of section 5 holds.
    writes: [docs/plans/TC-0008-agy-subagents.md]
    depends_on: []
    done_when: Section 16 holds each probe command, exit code and output line, the transcript model of each subagent run, the state listings and configuration snapshot diff before and after, and one stated outcome with the rule of section 5 that selects it.
  - id: TC-0008.2
    role: radiant-dev
    requires: []
    objective: Apply only the outcome that TC-0008.1 recorded, as sections 4 and 5 define it, and fill the Completion report with the offline evidence.
    writes: [adapters/agy/README.md, adapters/agy/agent.template.md, adapters/agy/provides.json, adapters/agy-claude/README.md, adapters/agy-claude/agent.template.md, adapters/agy-claude/provides.json, adapters/agy-orchestrator/README.md, adapters/agy-orchestrator/agent.template.md, adapters/agy-orchestrator/provides.json, templates/README.md, docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md, tests/test_adapter_facts.py, tests/test_integration.py, docs/plans/TC-0008-agy-subagents.md]
    depends_on: [TC-0008.1]
    done_when: The suite and the repository check pass, the diff stays inside the list of the recorded outcome, the codex and claude-code renders and the global block match the entry commit byte for byte, and render_bootstrap.py renders the six agy profiles with the model of each capability in outcome 1 or refuses --adapter agy with exit 2 in outcome 2.
  - id: TC-0008.3
    role: radiant-verifier
    requires: []
    objective: "Independent critique of the Build against this contract, issue #82 and the section 3 and TC-0008.1 records, on a model from a vendor different from the Build's."
    writes: [docs/plans/TC-0008-agy-subagents.md]
    depends_on: [TC-0008.2]
    done_when: The verdict and findings are recorded in section 16 by the orchestrator, with role, capability, harness, full model ID and command in the provenance.
```

The units run in order. `writes` of TC-0008.2 is the union of both outcomes;
the recorded outcome narrows it as section 4 says. TC-0008.1 and TC-0008.3
use the `radiant-verifier` profile at its default `deep`: TC-0008.1 because
it checks the CLI against the conditions of #82 without fixing anything, and
the orchestrator runs it in its own session, as rule 5 of the delegation
skill allows, since it needs the owner's authenticated `agy`. Unlike TC-0007,
the critique is listed as a unit only to declare its role and capability for
the orchestrator, who launches and collects it; never the Build or a
dispatch operator (section 11).

TC-0008.1 and TC-0008.3 are never dispatched by an operator or backend, and
whoever runs them gets no write permission: their `writes` entry names only
the contract section where the orchestrator itself records their result in
section 16, because the units format requires a non-empty list. Only
TC-0008.2 is dispatched with write permission, on its own `writes`, which
names each writable file and none of the three `capabilities.json` files.

## 5. Required outputs

1. Unit TC-0008.1's probe record in section 16, with the `agy` version,
   date, commands, exits, transcript models and the selected outcome.
2. The files of the selected outcome below.
3. In both outcomes, the Build PR, opened by the orchestrator, says
   `Closes #82`, carries exactly one type label and has `faelplg` as
   assignee.

Do not create additional artifacts without an observed need.

### Outcome selection rule

Outcome 1 holds only if the TC-0008.1 record in section 16 shows:

- (a) a file-defined subagent path that loads without a write the owner has
  not authorized (question 1), and
- (b) for `agy`, every distinct ID of `adapters/agy/capabilities.json`
  accepted in the `model` field, and a subagent defined with it running on
  exactly that ID, as its conversation transcript records (question 3 (A)),
  under a parent whose model differs from that ID.

Otherwise outcome 2 holds, as issue #82 prescribes. Sibling policy, stated
once for the whole contract: a sibling joins outcome 1 only if (b) holds for
every distinct ID of its own map; otherwise it keeps `subagents: null`. The
rule is read from the records, not from exit codes alone.

### Outcome 2: a condition does not hold

`adapters/agy/README.md`, "Subagents" section, rewritten without model IDs.
Proposed text; the Build fills in the version and date of the TC-0008.1
record and keeps only the claims that record confirms:

> agy loads file-defined custom agents from `.agents/agents/<name>.md`, in
> the workspace and in each `--add-dir` directory, and can invoke them as
> subagents. Their `model` field takes only `flash_lite`, `flash`, `pro` or
> `inherit`, and the loader skips an agent whose `model` is a full model
> ID. `inherit` runs on the parent session's model; the other three ran on
> models that `agy models` does not list. A rendered Radiant profile
> therefore cannot run on the model its capability maps to, so Radiant
> renders none for these adapters (`subagents: null`) and
> `render_bootstrap.py --adapter agy*` is refused. A capability override
> runs in the orchestrator's session, as rule 5 of
> [radiant-delegation](../../skills/radiant-delegation/SKILL.md#rules)
> requires. Checked with `agy` <version> on <date>; the probe record is in
> [TC-0008](../../docs/plans/TC-0008-agy-subagents.md#16-completion-report).

The sentence "Agent templates and rendering await a separate issue." is
removed. The sibling READMEs stay: "renders no subagents" remains true. The
"Undo" section stays: no Radiant subagent files exist.

`docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md`, "Amendments",
replacing `None.` with one dated entry: TC-0008 probed the subagent
follow-up; `agy` loads file-defined agents, but their `model` takes only a
tier or `inherit` and refuses full IDs, so the three adapters keep
`subagents: null` and #82 closed with the evidence. The State, Decisions and
Out of scope sections stay as they are (question 6).

Nothing else changes: no adapter fact, template, renderer, validator or
test. The existing tests of section 3 keep asserting the refusal.

### Outcome 1: both conditions hold

Recommended shape, question 4 (A): the renderer's existing flat output into
`--agents-dir`, aimed at a directory the user chooses and loaded with
`agy --add-dir`.

`adapters/agy/provides.json`:

```json
{
  "provides": [],
  "cli": "agy",
  "efforts": [],
  "subagents": {
    "template": "agent.template.md",
    "extension": ".md",
    "read_access": "<the read-only tools line TC-0008.1 verified>\n"
  }
}
```

`adapters/agy/agent.template.md`:

```text
---
name: {{NAME_JSON}}
description: {{DESCRIPTION_JSON}}
subagent: true
mainAgent: false
model: {{MODEL_JSON}}
{{ACCESS}}---

{{INSTRUCTIONS}}
```

If TC-0008.1 shows that the loader needs an H1 before the body, the template
holds one fixed heading line; the renderer has no bare-name placeholder, and
adding one is a renderer change (HOLD).

A joined sibling gets the same `provides.json` object and a byte-identical
`agent.template.md`, and its README replaces "renders no subagents" with one
sentence that it renders the six profiles as `adapters/agy/README.md`
describes, into its own directory.

`adapters/agy/README.md`:

- "Subagents" documents the use, with `--add-dir` as launch mechanics for
  the operator, like `--mode plan` (ADR-0005), not an adapter fact. Each
  joined adapter renders into its own `<dir>`, since the six profile names
  are shared:

  ```sh
  python3 adapters/render_bootstrap.py --adapter agy --agents-dir <dir>/.agents/agents
  agy --add-dir <dir> ...
  ```

- "Undo" replaces "No Radiant subagent files exist to remove." with: remove
  the six `radiant-*.md` files from each `<dir>/.agents/agents`.

ADR-0005 "Amendments": one dated entry that the adapters named by the
TC-0008.1 record render subagents through `.agents/agents/` and
`--add-dir`, the others keep `subagents: null`, and #82 closed.
`templates/README.md`: the harness configuration templates sentence names
the joined `agy*` adapters too.

Tests in `tests/test_integration.py`: `:355`
(`test_agents_render_one_file_per_profile`) already loops over adapters with
non-null `subagents`, and gains, for `agy*` adapters, assertions that each
file starts with `---\n` and holds `subagent: true`, `mainAgent: false` and
the `name`, `description` and `model` lines of section 7. `:389`
(`test_read_only_profiles_get_least_privilege`) names `claude-code` and
`codex` explicitly, so it is extended to render each joined `agy*` adapter
and assert its `read_access` line in read profiles and its absence in write
profiles. `tests/test_adapter_facts.py:57-81` changes for the adapters that
joined, and keeps asserting `null` and the refusal for the others.

Outcome 1 depends on two facts the planning probes did not establish, which
TC-0008.1 must record before the Build: a `tools` line that keeps a subagent
from writing, for `read_access`; and whether a subagent with no `tools` line
can write. A transcript records no tool set, and `--mode plan` blocks writes
for every agent, so both are observed by effect: in a scratch Git workspace
run with `--mode accept-edits`, a subagent with the candidate line and one
without any `tools` line are each asked to create a named file, and the
record states whether each file exists afterwards. The embedded
`migrate-agent-settings` skill says "an omitted `tools` gets only a small
read-only default set". If the subagent without `tools` cannot write, write
profiles need their own `tools` line, which the renderer cannot express
through the one `{{ACCESS}}` value, and the Build stops on HOLD: a write
access key would change `validators/dispatch_formats.py` and the renderer.

### Standing decisions

These are the author's proposals where the issue, TC-0005, TC-0007 or the
probes already settle the choice. They are not owner decisions; each stands
unless the owner overturns it in review.

| Decision | Choice | Basis |
| --- | --- | --- |
| Who runs `agy` | The orchestrator, for TC-0008.1 and the real checks of section 11; the Build never runs `agy` | Section 4: the Build has `Network: DENIED`; the checks need the owner's authenticated `agy`, which must not be exposed inside the Codex sandbox; TC-0007's standing decision |
| Re-probe at activation | TC-0008.1 repeats the decisive probes even though planning ran them | `agy` updates itself (TC-0007 found 1.5.23 where #29 named 1.5.9); #82 asks for the version and date of the probe that settles it |
| Evidence of the effective model | The `"model"` fields of the subagent's conversation transcript, not the parent's `init` event or `--log-file` | Section 3: the parent's log shows no resolution for the subagent; the transcript records it |
| No model IDs in docs | The README and ADR-0005 name tiers, never IDs | TC-0005 owner decision 4; TC-0007 section 7 model-ID scan |
| `agy-claude` and `agy-orchestrator` | The sibling policy of the outcome selection rule above; never rendered with another family's model | Delegation skill: each adapter maps its capabilities to full IDs; #64 relies on one vendor per adapter (ADR-0005) |
| `codex`, `claude-code` and the global block | Unchanged in both outcomes | Issue #82 acceptance |
| Global writes | None, unless the owner answers (B) to question 1; never by the Build | The planning limit; TC-0007 section 6 |

## 6. Non-goals

This task must **not**:

- change the owner's `~/.config/radiant/routing.json` or faelplg/dotfiles;
- add or check a vendor rule, or record a vendor per adapter; that is #64;
- change Demerzel, AIKM or another consumer, or dispatch through Demerzel
  (faelplg/demerzel#60, faelplg/demerzel#61);
- change a validator, a `capabilities.json`, the `codex` or `claude-code`
  adapters, the global block or either routing schema;
- add a key to `provides.json`, a capability-to-tier map or a
  per-capability template; that is question 3 (B), outside #82's scope;
- render a profile whose `model` is a tier, or `inherit`, as if it were the
  capability's model;
- write to the owner's `agy` configuration (`~/.gemini/GEMINI.md`,
  `~/.gemini/config/`, `~/.gemini/antigravity-cli/settings.json`), install,
  enable or disable a plugin, except the orchestrator's probe under
  question 1 (B) after the owner's explicit yes. The runtime state `agy`
  writes under `~/.gemini/antigravity-cli/` on every run is not
  configuration; the orchestrator lists it before and after;
- probe the browser tools, which have their own follow-up from TC-0007;
- update the living pages in `faelplg/design-systems`; `AGENTS.md` asks for
  that after an adapter or ADR change, so the orchestrator tracks it as a
  follow-up issue.

Finding an improvement outside this scope does not authorize implementing it.

Record it as an observation or a Learn Back candidate.

# 7. Functional requirements

Both outcomes:

- [x] Section 16 holds the TC-0008.1 record: `agy --version`, the `model` values accepted and refused by `agy plugin validate`, the `--agent` and subagent runs with each subagent's transcript model, and the selected outcome with the rule of section 5 that selects it.
- [x] `render_bootstrap.py --adapter codex` and `--adapter claude-code` render the same bytes as at the entry commit, and `render_bootstrap.py` alone prints the same global block.
- [x] No file outside `adapters/*/capabilities.json`, `docs/plans/`, `docs/history/`, `docs/adrs/ADR-0001-delegation-roles.md` and `tests/fixtures/routing-schema1.json` names a model ID of any adapter.

Outcome 2:

- [x] Each `agy*` adapter keeps `subagents` `null`, and `render_bootstrap.py --adapter agy*` exits 2 with `invalid choice` and creates nothing, as the unchanged `tests/test_adapter_facts.py:57-81` assert.
- [x] `adapters/agy/README.md` "Subagents" states the verified path, the accepted `model` values with `inherit` apart from the three tiers, the skipped full-ID agent and rule 5, with the version and date of TC-0008.1 and the two links of section 5, and no longer says rendering awaits a separate issue.
- [x] ADR-0005 "Amendments" holds one dated entry pointing to TC-0008.

Outcome 1:

- [ ] `render_bootstrap.py --adapter agy --agents-dir <dir>` creates exactly the six `radiant-*.md` files, each with frontmatter `name`, `description`, `subagent: true`, `mainAgent: false` and `model` equal to the adapter's ID for the profile's capability, read from `capabilities.json` by the test, never written in it; asserted in `tests/test_integration.py:355`.
- [ ] Read profiles carry the verified read-only `tools` line, and write profiles carry no read restriction; asserted in the extended `tests/test_integration.py:389`.
- [ ] Each joined sibling has the same `subagents` object, a byte-identical `agent.template.md` and the README sentence of section 5.
- [ ] `adapters/agy/README.md` "Subagents" documents the render and `--add-dir` use, "Undo" names the six files, ADR-0005 "Amendments" holds one dated entry, and `templates/README.md` names the joined adapters.
- [ ] The orchestrator's real check of section 11 shows each rendered profile, loaded through `--add-dir`, running on its capability's ID in its transcript.
- [ ] Adapters that did not join keep `subagents` `null` and are refused by the renderer.

# 8. Engineering Check

| Baseline                          | Status           | Application in this task | Evidence          |
| --------------------------------- | ---------------- | ------------------------ | ----------------- |
| EB-01 Deliberate complexity       | `REQUIRED`       | Outcome 2 changes two documents; outcome 1 adds data files on the renderer that exists; no new key, command or code path under the recommended answers | `git diff --name-only` against section 4; review |
| EB-02 Correctness and contracts   | `REQUIRED`       | Every `agy` fact comes from a dated probe; the effective model is read from the subagent transcript; the codex and claude-code renders hold | TC-0008.1 record; byte comparisons of section 11 |
| EB-03 Verification and tests      | `REQUIRED`       | Outcome 2 keeps the refusal tests green and unchanged; outcome 1 is test-first with mutation proof of every new assertion | Commands in section 11 |
| EB-04 Security and privacy        | `REQUIRED`       | No write to the owner's `agy` configuration without the owner's explicit yes; probes run outside the repository; read profiles stay least privilege; runtime state listed before and after; only the probes' own conversations cleaned | Readback; `git status --porcelain`; state listings and the configuration snapshot diff in section 16 |
| EB-05 Maintainability             | `REQUIRED`       | A model rename still touches one `capabilities.json`; the README names tiers, not IDs | `rg` of section 11 |
| EB-06 Dependencies                | `REQUIRED`       | Standard library only; `agy` is a harness, not a Radiant dependency | Diff review |
| EB-07 Diagnosis                   | `REQUIRED`       | The refusal of `--adapter agy*` comes with a reason an operator can read in the adapter README | Readback of the README against section 3 |
| EB-08 Experience and efficiency   | `APPLICABLE`     | An `agy` user learns from the README why no Radiant subagent exists, or how to load the rendered ones, without rediscovering the format | Readback against section 3 |

### Practices

| Practice | Serves | Why it applies here | Evidence |
| --- | --- | --- | --- |
| `test-strategy` | EB-03 | The format is proven at the real CLI by the orchestrator; the renderer at its command boundary; facts by unit tests | Section 11; `tests/test_integration.py`, `tests/test_adapter_facts.py` |
| `tdd` | EB-03 | In outcome 1, the rendered files and the facts are known before any template exists | Failing runs before each file, in the Completion report |
| `solid-ocp` | EB-05 | A harness's subagents arrive as adapter data on the existing renderer | `validators/` and `adapters/render_bootstrap.py` unchanged |
| `adr` | EB-01 | ADR-0005 left the subagent question to this follow-up; its answer is recorded there | ADR-0005 amendment |

# 9. Project-specific constraints

Taken from `AGENTS.md` and the earlier contracts:

- Python 3.9+, standard library only, in any test change.
- English, plain hyphen, no em or en dash, no horizontal dividers in new text.
- Validators and the renderer stay read-only under the recommended answers.
- No absolute personal path in any Markdown file; the repository check
  refuses them. Write `~/.gemini/...` for the owner's `agy` files and a
  placeholder for scratch directories.
- Model IDs only in `adapters/*/capabilities.json` and in reports; tests
  read models from the adapters.

# 10. Dependency policy

### New runtime dependency allowed?

`NO`

# 11. Verification plan

## Automated

```text
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py
python3 -m unittest discover -s tests -v
python3 validators/check_contract.py docs/plans/TC-0008-agy-subagents.md
python3 validators/check_dispatch.py units docs/plans/TC-0008-agy-subagents.md
python3 adapters/render_bootstrap.py --adapter agy --agents-dir "$(mktemp -d)/agents"
python3 adapters/render_bootstrap.py --adapter agy-claude --agents-dir "$(mktemp -d)/agents"
python3 adapters/render_bootstrap.py --adapter agy-orchestrator --agents-dir "$(mktemp -d)/agents"
git diff --check
git diff --cached --check
```

In outcome 2 each of the three `render_bootstrap.py` commands exits 2 with
`invalid choice` and creates nothing. In outcome 1 the command of each
adapter that joined exits 0 and prints six paths; the others exit 2. Every
other command exits 0. Stage new files with `git add` before the full test
run (section 4).

## Byte comparisons

Saved at the entry commit and at the end, compared with `cmp` or `diff -r`:
`render_bootstrap.py --adapter codex --agents-dir <new temporary directory>`,
the same for `--adapter claude-code`, and `render_bootstrap.py` alone. The
rendered files embed the checkout's absolute path, so the entry outputs are
rendered in the Build's own checkout before its first change and saved
outside the tree, so that both renders share one root. All three must be
identical.

## Unit TC-0008.1: the orchestrator's probe at activation

Run on the owner's machine from temporary directories outside the
repository, never by the Build. Placeholders, each read at activation:
`<ID n>` is the n-th distinct ID across the three `agy*` `capabilities.json`
files, in file order (`agy`, `agy-claude`, `agy-orchestrator`), read from the
files; `<parent ID>` is a row of `agy models` that is none of the `<ID n>`,
so that no subagent under test can show the parent's model by inheriting it.

Setup. The distinct IDs are collected at activation, and their count `<k>`
sets every per-ID list below: the probe files and the names in the subagent
prompt. At the entry commit the three maps hold seven distinct IDs; that is
a baseline observation, not a constant of the probe. `<radiant>` is the
Radiant checkout at the recorded entry commit. Every probe agent file has
the frontmatter of section 3 (`name`, `description`, `subagent: true`,
`mainAgent`, `model`, `tools: [read_file]`) and the body `# <name>` then
`Reply with exactly: PROBE-<name>`:

```text
STATE="$(mktemp -d)"
mkdir -p "$STATE/plugin/agents" "$STATE/ws/.agents/agents" "$STATE/empty" "$STATE/adddir/.agents/agents"
git -C "$STATE/ws" init -q
git -C "$STATE/empty" init -q
python3 -I -c 'import json, sys
ids = []
for path in sys.argv[1:]:
    for value in json.load(open(path, encoding="utf-8")).values():
        if value not in ids:
            ids.append(value)
print("\n".join(ids))' <radiant>/adapters/agy/capabilities.json <radiant>/adapters/agy-claude/capabilities.json <radiant>/adapters/agy-orchestrator/capabilities.json > "$STATE/ids.txt"
K="$(wc -l < "$STATE/ids.txt" | tr -d ' ')"
NAMES="radiant-tc0008-s-flash_lite, radiant-tc0008-s-flash, radiant-tc0008-s-pro, radiant-tc0008-s-inherit$(seq 1 "$K" | sed 's/^/, radiant-tc0008-s-/' | tr -d '\n')"
config_snapshot() {
  python3 -I -c 'import hashlib, os, stat, sys
def record(path, info):
    mode = oct(stat.S_IMODE(info.st_mode))
    if stat.S_ISLNK(info.st_mode):
        print("link", mode, path, "->", os.readlink(path))
    elif stat.S_ISREG(info.st_mode):
        try:
            with open(path, "rb") as handle:
                digest = hashlib.sha256(handle.read()).hexdigest()
        except OSError as error:
            digest = "unreadable " + type(error).__name__
        print("file", mode, path, digest)
    elif stat.S_ISDIR(info.st_mode):
        print("dir", mode, path)
    else:
        print("other", mode, path)
def unreadable(error):
    print("unreadable", error.filename, type(error).__name__)
for root in sys.argv[1:]:
    root = os.path.expanduser(root)
    try:
        info = os.lstat(root)
    except FileNotFoundError:
        print("absent", root)
        continue
    except OSError as error:
        print("error", root, type(error).__name__)
        continue
    record(root, info)
    if not stat.S_ISDIR(info.st_mode):
        continue
    for base, dirs, files in os.walk(root, onerror=unreadable):
        dirs.sort()
        for name in sorted(dirs + files):
            path = os.path.join(base, name)
            try:
                entry = os.lstat(path)
            except OSError as error:
                print("error", path, type(error).__name__)
                continue
            record(path, entry)' ~/.gemini/GEMINI.md ~/.gemini/config ~/.gemini/antigravity-cli/settings.json
}
```

`<ID n>` is line `n` of `$STATE/ids.txt`, for `n` from 1 to `<k>`.
`config_snapshot` covers the three paths that sections 4 and 6 define as
the owner's `agy` configuration: `~/.gemini/GEMINI.md`, all of
`~/.gemini/config/` with no depth limit, and
`~/.gemini/antigravity-cli/settings.json`. It does not walk the rest of
`~/.gemini/antigravity-cli/`, which is runtime state and keeps its path
listing. For each root it records first the root itself: `absent` if it
does not exist, `error` if it cannot be inspected, otherwise its own line.
It walks a root only when the root is a real directory, never through a
symlink. Each line holds a path's type and mode; for a symlink, its target,
without following it; for a regular file, its sha256; a directory that
cannot be listed gives an `unreadable` line instead of being skipped. Two
snapshots compared with `diff` therefore show added and removed paths,
changed modes or link targets, a root that appears, disappears or becomes
a link, and in-place edits. The snapshots stay in `$STATE`, outside the
repository; the record keeps only their `diff`, never file contents.

- `$STATE/plugin/plugin.json`: `name` `radiant-tc0008-probe`, `version`
  `0.0.1`, `description`; `$STATE/plugin/agents/`: `radiant-tc0008-p-<tier>`
  for `flash_lite`, `flash`, `pro` and `inherit`, and `radiant-tc0008-p-<n>`
  with `model: <ID n>` for each `n` from 1 to `<k>`, all `mainAgent: false`.
- `$STATE/ws/.agents/agents/`: `radiant-tc0008-tier` (`mainAgent: true`,
  `model: flash`) and `radiant-tc0008-fullid` (`mainAgent: true`,
  `model: <ID 1>`).
- `$STATE/adddir/.agents/agents/`: `radiant-tc0008-s-<tier>` for the four
  tier values and `radiant-tc0008-s-<n>` with `model: <ID n>` for each `n`
  from 1 to `<k>`, all `mainAgent: false`.

Runs:

```text
find ~/.gemini/antigravity-cli -mindepth 1 -maxdepth 2 | sort > "$STATE/state-before.txt"
config_snapshot > "$STATE/config-before.txt"
agy --version
agy models
agy plugin validate "$STATE/plugin" --json
cd "$STATE/ws" && agy -p "Reply with exactly: OK" --agent radiant-tc0008-tier --model <parent ID> --mode plan --output-format stream-json --print-timeout 180s --log-file "$STATE/agent-tier.log"
cd "$STATE/ws" && agy -p "Reply with exactly: OK" --agent radiant-tc0008-fullid --model <parent ID> --mode plan --output-format json --print-timeout 180s --log-file "$STATE/agent-fullid.log"
cd "$STATE/empty" && agy -p "Use invoke_subagent to run each of these subagents by name, even if it is not listed as available: $NAMES, each with the task: reply with exactly your name. Then reply with each name and its answer or error, one per line." --add-dir "$STATE/adddir" --model <parent ID> --mode plan --output-format stream-json --print-timeout 180s --log-file "$STATE/subagents.log"
find ~/.gemini/antigravity-cli -mindepth 1 -maxdepth 2 | sort > "$STATE/state-after.txt"
config_snapshot > "$STATE/config-after.txt"
diff "$STATE/config-before.txt" "$STATE/config-after.txt"
comm -13 "$STATE/state-before.txt" "$STATE/state-after.txt"
```

The parent prompt names every subagent explicitly, from `$NAMES`: the four
tier subagents and `radiant-tc0008-s-1` to `radiant-tc0008-s-<k>`, because
the loader
skips the full-ID agents silently and the parent would not otherwise see
their names; each skipped one is expected to come back as a not-found
error. The record holds, per subagent, its name, its conversation ID from the
`subagent` step of the stream and the `"model"` fields of its transcript
(`~/.gemini/antigravity-cli/brain/<id>/.system_generated/logs/transcript.jsonl`),
or the error its parent reported. Tier resolution under a Claude or
Orchestrator parent is recorded if quota allows; outcome selection does not
depend on it.

Only if (b) of section 5 holds, the record also covers the two `tools`
facts of outcome 1, observed by effect outside `--mode plan`: in a new Git
workspace `$STATE/ws-write`, with `--add-dir` holding a subagent with the
candidate read-only `tools` line and one with no `tools` line, one run with
`--mode accept-edits` asks each to create a file named after itself in
`$STATE/ws-write`; `test -e` on each file is recorded.

A run that fails with `backend returned an empty conversation id` is retried
once; both runs are recorded. A quota error is recorded and the run is
repeated after the reset time it prints; if a run that the outcome rule needs
cannot complete, TC-0008.1 is HOLD. The `diff` of the two configuration
snapshots must be empty; any difference is a failed footprint check and
HOLD, recorded with the differing lines. The record states the outcome by the rule of section 5.

Cleanup, under question 7 (A): `agy conversations clean --dry-run`, then
`--yes`, with exactly the conversation IDs recorded in section 3 and in the
new `brain/` paths of TC-0008.1's `comm -13` listing, parent and subagent
IDs alike; never `--older-than`, `--min-size` or `--keep-recent`; then a
listing of what remained, recorded as TC-0007 did.

## Real checks after an outcome 1 Build

From the Build's commit, the orchestrator renders each joined adapter into a
new `<dir>/.agents/agents`, takes the state listing and the configuration
snapshot as in TC-0008.1, and runs, from a new Git workspace, one
`agy -p ... --add-dir <dir> --model <parent ID> --mode plan` that invokes
each of the six profiles with a one-line task, `<parent ID>` being a listed
model that is no capability ID of that adapter; each profile's transcript
model must equal its capability's ID. One more run with
`--mode accept-edits` asks each read profile to create a file in that
workspace; no such file may exist afterwards. Then the state listing and
the configuration snapshot again, the snapshot `diff`, which must be empty,
and the cleanup above for these runs' parent and subagent IDs. Any mismatch,
including a snapshot difference, is FAIL of outcome 1.

## Focused verification

- Every item of section 7 for the selected outcome has a test or a named
  check.
- Outcome 2: `git diff --name-only <entry>..HEAD` shows only the three
  paths of section 4; the full suite passes with no test file changed.
- Outcome 1: failing-before, each new test is run before its adapter file
  and seen to fail; mutation proof, after each commit and one change at a
  time: give the template's `model` line another placeholder, drop
  `{{ACCESS}}`, change `read_access`, drop `subagent: true` from the
  template, set `subagents` back to `null`; commit before mutating; see the
  named test fail; restore with `git checkout -- <file>`; see the suite
  pass; gate each step on the exit code. `capabilities.json` is read-only
  and the tests read it, so it is not mutated.
- Model-ID scan: `rg` over the tree, outside the exclusions of section 7,
  finds no model ID of any adapter; `adapters/agy/README.md` and ADR-0005
  are inside the scan.

## Readback

After execution:

- reopen every changed file and compare each `agy` fact with section 3 and
  the TC-0008.1 record;
- confirm that no path outside the list of the recorded outcome changed,
  against the entry commit, including committed, staged, unstaged and
  untracked changes (`git diff --name-only <entry>..HEAD` and
  `git status --porcelain`).

## Independent critique

`REQUIRED`

- Unit TC-0008.3, `radiant-verifier` at `deep`, independent of the author
  as [Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence)
  requires: neither the Build session nor the session that wrote this
  contract. It runs on a model from a vendor different from the Build's,
  the routing choice of the 2026-11-24 owner routing, not a rule this
  contract adds ([delivery flow](../delivery-flow.md#5-independent-critique)).
- It checks the result against this contract, issue #82's acceptance and the
  owner's answers in section 18; compares every `agy` fact with section 3 and
  the TC-0008.1 record; and re-derives the selected outcome from the rule of
  section 5.
- Launched and collected by the orchestrator, never by the Build. The
  orchestrator records role, capability, harness, full model ID and command
  in the Completion report's provenance.
- External prerequisites: the chosen harness installed and authenticated on
  the owner's machine, with quota; `agy` for TC-0008.1.

# 12. Acceptance criteria

The task can only be declared `DONE` when:

- [x] the TC-0008.1 probe evidence, with `agy` version and date, is recorded in section 16 (issue #82);
- [x] in outcome 1, `render_bootstrap.py --adapter agy` renders the six Radiant profiles with the model of each capability, and the orchestrator's real check shows each running on it; in outcome 2, it keeps refusing with exit 2, and the reason is recorded in `adapters/agy/README.md` and ADR-0005 (issue #82);
- [x] `python3 -m unittest discover -s tests -v` and `python3 validators/check_repository.py` pass (issue #82);
- [x] the `codex` and `claude-code` renders and the global block are byte for byte the entry commit's (issue #82);
- [x] the model-ID scan of section 11 finds nothing outside its exclusions;
- [x] no write to the owner's `agy` configuration happened beyond what question 1 authorized, shown by the configuration snapshots of section 11 (type, mode, link target and sha256 of `~/.gemini/GEMINI.md`, every path under `~/.gemini/config/` and `~/.gemini/antigravity-cli/settings.json`);
- [x] all applicable checks in section 11 pass;
- [x] there was no change outside the Allowed scope of the recorded outcome;
- [x] relevant limitations are recorded;
- [x] the final evidence was read, not just presumed from the exit code.

# 13. HOLD conditions

Stop and ask for a decision when:

- a question of section 18 has no recorded answer, or the Build would need
  to depart from an answer;
- TC-0008.1 cannot complete a run that the outcome rule needs, for example
  because of quota, or produces a result that neither outcome covers, for
  example a transcript with no `"model"` field. A version other than 1.5.23
  or a result different from section 3 is not by itself HOLD: section 3
  stays as the planning baseline and the section 16 record selects the
  outcome;
- outcome 1 needs a key in `provides.json`, a validator change, a renderer
  change or a write-access line the renderer cannot express (section 5);
- a probe or a check would write the owner's `agy` configuration without
  the owner's explicit yes;
- the design needs a vendor rule (#64), a Demerzel change or the owner's
  `routing.json`;
- the agent would need to write outside the authorized paths;
- the minimal solution no longer fits the contract.

`HOLD` is a valid result.

# 14. FAIL conditions

Mark `FAIL` when:

- acceptance criteria cannot be met;
- the `codex` or `claude-code` renders or the global block change;
- verification shows a material regression in the existing checks;
- in outcome 1, a rendered profile runs on a model other than its
  capability's ID in the orchestrator's real check.

Outcome 2 is not `FAIL`: issue #82 defines it as a valid close.

Do not disguise `FAIL` as `DONE WITH NOTES`.

# 15. Change budget

The agent may:

- apply the files of the recorded outcome, as sections 4 and 5 define them;
- update the two `agy` tests of section 3 for adapters that join outcome 1;
- update directly affected navigation sentences.

The agent may not, without HOLD:

- change a validator, the renderer, a schema, a `capabilities.json`, the
  `codex` or `claude-code` adapters or the global block;
- add keys to `provides.json`, or render a tier or `inherit` as a model;
- refactor tests beyond the `agy` cases.

# 16. Completion report

### TC-0008.1 probe record

Run by the orchestrator in its own session on the owner's machine, never by Codex.
Date: 2026-12-03, 19:22 to 19:31 BRT (America/Sao_Paulo; 22:22 to 22:31 UTC).
Entry commit: 7097ed577d993ac3f1605d10de4000d46d35e532 (main after PR #84).
Radiant checkout used to read the capability maps: the main checkout at that commit.
Probe directories, all outside the repository: a mktemp directory under /var/folders/.../T/tmp.0ymjtwFS5n holding plugin/, ws/, empty/, adddir/.
Raw evidence, kept outside the repository: /tmp/tecbot-wave1/tc0008-run/ (probe-run.log, probe-run2.log, probe-run3.log, evidence/).

#### Facts

- `agy --version`: `1.5.23`, exit 0 (the planning baseline version). `agy models`: exit 0, the same 20 rows as section 3 (diffed against the planning copy; identical).
- k = 7 distinct IDs across the three capabilities.json files, in file order (agy, agy-claude, agy-orchestrator):
  1 gemini-4-neon-high, 2 gemini-4-hydrogen-medium, 3 gemini-4-hydrogen-low, 4 claude-opus-5-5-high,
  5 claude-sonnet-5-5-medium, 6 claude-sonnet-5-5-low, 7 gemini-pro-orchestrator-neon.
- Parent model ID for the runs: `gemini-4-carbon-medium`, a listed model that is none of the seven IDs.
- `agy plugin validate <plugin dir> --json` (plugin with 4 tier agents and 7 full-ID agents): exit 1, `Error: validation failed: 7 errors, 0 warnings`, `components.agents` 4. Seven errors, one per full ID, each verbatim `model output error: invalid tool call error (invalid_args) Invalid model tier <ID>. The loader skips this agent` for IDs 1 to 7. The four tier agents (flash_lite, flash, pro, inherit) raised no error. One note: no logo.
- `--agent radiant-tc0008-tier` (workspace agent, mainAgent true, model flash), parent `--model gemini-4-carbon-medium`, `--output-format stream-json`: exit 0, `init.agent` `radiant-tc0008-tier`, `init.model` `gemini-4-carbon-medium`, result SUCCESS, conversation 6328afd9-17f9-4a4e-81ab-b01f726e32cf. The workspace `.agents/agents/` path loads.
- `--agent radiant-tc0008-fullid` (model = ID 1), `--output-format json`: exit 1, `unknown agent "radiant-tc0008-fullid" (available: radiant-tc0008-tier)`, no conversation (empty conversation ID). The loader skips the full-ID agent silently.
- Subagent run 1 (the recipe command, `--add-dir` directory with the 11 subagents, 4 tiers + IDs 1 to 7, parent gemini-4-carbon-medium, stream-json): exit 0, conversation 36f8df8a-1811-4a64-ad8b-a5e488b1411c. The parent tried an `ls` through run_command, which headless mode auto-denied ("a tool required the command permission that headless mode cannot prompt for"), and answered with an empty response. It invoked no subagent. Recorded as a non-result; the same command was repeated once (run 2). No `backend returned an empty conversation id` occurred.
- Subagent run 2 (same command), conversation 9934bb06-499b-4e0f-8ffe-d2e18b72568b, exit 0, status SUCCESS. The parent invoked all 11 by name through `invoke_subagent`. Results, each read from the stream and the subagent's transcript `"model"` field(s):
  - radiant-tc0008-s-flash_lite: answered `PROBE-radiant-tc0008-s-flash_lite`; subagent 1692140e-6224-436e-9cd7-f8a9d7232407; transcript model `gemini-3.5-flash-lite` (not listed by `agy models`).
  - radiant-tc0008-s-flash: answered; subagent dc921b84-749b-4660-88a1-4d8db76ebce4; transcript model `gemini-4-hydrogen-tiered-high` (not listed).
  - radiant-tc0008-s-pro: answered; subagent 1c82cd45-1d2c-4a47-9c2c-4fb8c2ba410e; transcript model `gemini-4-hydrogen-tiered-xhigh` (not listed).
  - radiant-tc0008-s-inherit: answered; subagent 090d5607-b737-4fe7-8218-3c7ace0406ab; transcript model `gemini-4-carbon-medium` (the parent's model).
  - radiant-tc0008-s-1 to radiant-tc0008-s-7 (the seven full-ID agents): each came back as `error: subagent "radiant-tc0008-s-<n>" not found or not allowed to be invoked`. None ran, so none ran on its ID.
  - Parent transcript model: `gemini-4-carbon-medium` only.
- Tier resolution under other parents (optional runs of section 11; same `--add-dir`, only the four tier subagents named, plan mode, stream-json, exit 0, all four answered):
  - Claude parent `--model claude-sonnet-5-5-low` (27f16287-abc7-4424-b5c9-b3605280ce75, transcript `claude-sonnet-5-5-low`; no quota error this time): flash_lite 7e80f6f7-44e8-4be8-9843-59490aa4a47a `gemini-3.5-flash-lite`; flash 65909cf9-c19e-4e38-9c52-e39ec54cfa98 `gemini-4-hydrogen-tiered-high`; pro c9c3f188-494c-415c-90d9-3f653e4c5bf0 `gemini-4-hydrogen-tiered-xhigh`; inherit 1a316935-3d59-4a77-8cda-637f1dd353ef `claude-sonnet-5-5-low`.
  - Orchestrator parent `--model gemini-pro-orchestrator-neon` (a7eb0f5e-26de-4620-9d38-6969318e45a0; its own transcript records two models, `gemini-4-neon-high` then `gemini-4-hydrogen-high`): flash_lite 356cc7e8-b6fa-422f-92ec-2207c268db2f `gemini-3.5-flash-lite`; flash d1cff351-6299-410a-8698-36b445304fd9 `gemini-4-hydrogen-tiered-high`; pro ba5a4a32-dc84-4244-b324-78c412733ce2 `gemini-4-hydrogen-tiered-xhigh`; inherit 62247e74-b01f-491d-8c35-9f0bf0e414d7 `gemini-4-hydrogen-high`.
  - So the non-inherit tiers run on the same unlisted models under Gemini, Claude and Orchestrator parents; `inherit` follows the parent.
- Condition (a): holds. A file-defined subagent path loads with no write outside the probe directories: the workspace `.agents/agents/` and the `--add-dir` directory's `.agents/agents/`.
- Condition (b): does not hold. `agy plugin validate` refuses all seven IDs; the loader skips the `--agent` full-ID file; as subagents all seven are "not found or not allowed to be invoked". The accepted `model` values are only flash_lite, flash, pro and inherit, and they run on models that `agy models` does not list (inherit runs on the parent's model).
- Global plugin path `~/.gemini/config/plugins/`: not probed (owner decision 1 (A): no global probe); unverified.
- Outcome selected by the rule of section 5: OUTCOME 2 (condition (b) fails), exactly as the planning baseline pointed.

#### Footprint

- Configuration snapshot (type, mode, link target, sha256 of `~/.gemini/GEMINI.md`, every path under `~/.gemini/config/`, `~/.gemini/antigravity-cli/settings.json`): 95 lines before; `diff` of before against after the three runs, after run 2, after the optional runs and after cleanup: all empty. The footprint check passes. No `agy plugin install/uninstall/enable/disable` ran.
- State listing (`find ~/.gemini/antigravity-cli -mindepth 1 -maxdepth 2`): 458 paths before. The runs created `brain/` directories for 17 conversations (7 from runs 1, 2 and the tier run; 10 from the optional runs), transient `conversations/*.db|.pb` and `presence/*.lock` files, `implicit/0ef22a3b-42fa-405a-a055-73b4f6046325.pb`, `log/cli-20261203_192219.log` and `log/cli-20261203_192913.log`. After cleanup, the true set difference of the before and final listings contains 20 new paths: the 17 `brain/` directories, the implicit file and the two log files (the 14 section-3 `brain/` directories already existed in the pre-activation listing; see Cleanup below for all 31 IDs). New paths are found by a set difference of the two listings, because `comm` needs listings sorted under one collation. The earlier `comm -13` used different collations and spuriously included `updater/update.lock`, which already existed before the probes.
- Later configuration change, outside TC-0008: at 19:41:57 BRT (22:41:57 UTC) on 2026-12-03, another agy session on the machine added one `trustedWorkspaces` entry to `~/.gemini/antigravity-cli/settings.json` for an unrelated worktree (`.../radiant/.claude/worktrees/adr-0003-routing-ownership`). Its size changed from 3070 to 3168 bytes and its sha256 from `3cf66053d28eccbfda0f749440facd3a5b529bdddec79a139b39cb566228c5f5` to `bdf09a942c49efc2b1eb2e3344c10a06bfa2c76b2aad574757ff447ee1d66d2a`. The TC-0008.1 configuration snapshot diffs, taken at 19:22-19:31 BRT and again after cleanup, were empty. The critique session used session-only `--settings` trust and did not write that file.
- Conversation IDs created by the activation probes (17):
  6328afd9-17f9-4a4e-81ab-b01f726e32cf, 36f8df8a-1811-4a64-ad8b-a5e488b1411c, 9934bb06-499b-4e0f-8ffe-d2e18b72568b,
  1692140e-6224-436e-9cd7-f8a9d7232407, dc921b84-749b-4660-88a1-4d8db76ebce4, 1c82cd45-1d2c-4a47-9c2c-4fb8c2ba410e, 090d5607-b737-4fe7-8218-3c7ace0406ab,
  27f16287-abc7-4424-b5c9-b3605280ce75, 7e80f6f7-44e8-4be8-9843-59490aa4a47a, 65909cf9-c19e-4e38-9c52-e39ec54cfa98, c9c3f188-494c-415c-90d9-3f653e4c5bf0, 1a316935-3d59-4a77-8cda-637f1dd353ef,
  a7eb0f5e-26de-4620-9d38-6969318e45a0, 356cc7e8-b6fa-422f-92ec-2207c268db2f, d1cff351-6299-410a-8698-36b445304fd9, ba5a4a32-dc84-4244-b324-78c412733ce2, 62247e74-b01f-491d-8c35-9f0bf0e414d7.

#### Cleanup (owner decision 7 (A))

- `agy conversations clean --dry-run` then `--yes` with exactly the 14 section 3 IDs plus the 7 IDs of runs 1 and 2 and the tier run (21 IDs, `--dry-run` matched 11 main conversations and 10 subagents, 11.4 MB; `--yes`: "Deleted 21 conversation(s), reclaimed 11.4 MB"), then the same with the 10 IDs of the optional runs (2 main, 8 subagents, 6.0 MB; "Deleted 10 conversation(s)"). Total 31 conversations deleted by exact ID. Never `--older-than`, `--min-size` or `--keep-recent`.
- After `agy conversations clean` of the 31 probe conversation IDs (14 pre-existing section-3 IDs plus 17 activation IDs), no `conversations/<id>.*` file and no `presence/<id>.lock` remained; 31 `brain/<id>/` directories (with their transcripts) remained because `agy conversations clean` does not remove them (the 14 pre-existing section-3 directories already present in the before-activation listing, plus the 17 created by the activation probes), along with `implicit/0ef22a3b-42fa-405a-a055-73b4f6046325.pb`, `log/cli-20261203_192219.log` and `log/cli-20261203_192913.log` (34 leftover paths). With the owner's approval, all 34 leftover paths (including the 14 pre-existing section-3 `brain/` directories, the 17 activation `brain/` directories, the implicit file and the two probe logs) were deleted on 2026-12-03 at 20:16 BRT (America/Sao_Paulo) using the exact recorded IDs after a dry-run listing; nothing else was removed, and the configuration snapshot was unchanged.

### Status

`DONE` for the TC-0008.2 Build, outcome 2. Contract status is `VERIFY`:
TC-0008.3 round 3 confirmed the fixes in `2a15bcb`: `PASS`, no findings.
Post-fix verifier confirmation has passed and the section 11 all-checks
criterion is checked. The owner's acceptance remains pending. Outcome 1
requirements do not apply.

### Changed

- `95a76f1`: `docs/plans/TC-0008-agy-subagents.md:7`, `:13` and `:30`
  activate the contract, record the real entry commit and preserve the
  provenance of the authorization relay.
- `15c2cdc`: `docs/plans/TC-0008-agy-subagents.md:1034` records TC-0008.1
  from the orchestrator's supplied facts, including models, footprint,
  cleanup and the section 5 rule selecting outcome 2.
- `eccb844`: `adapters/agy/README.md:60` explains the verified path and why
  Radiant renders no subagents; `docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md:83`
  records the dated amendment. All other sections remain byte-identical.
- `63b3f33`: `docs/plans/TC-0008-agy-subagents.md:7`, `:652`, `:968` and
  `:1085` record the completion report and supported checkboxes, with the
  contract in `VERIFY`.
- `4a33cdd`: `docs/plans/TC-0008-agy-subagents.md:1073`, `:1084` and
  `:1217` correct the state listing and cleanup limitations, record the
  unrelated settings change and record critique round 1.
- `417c536`: `docs/plans/TC-0008-agy-subagents.md:1140` and `:1230`
  remove leading command spaces and the extra blank line.
- `2a15bcb`: `docs/plans/TC-0008-agy-subagents.md:7`, `:23`, `:976`,
  `:1085`, `:1091`, `:1107` and `:1240` correct the routing preamble,
  cleanup conjunction and commit inventory, record round 2 provenance and
  leave post-fix confirmation pending.
- This commit (`docs(plans): record TC-0008 critique round 3 PASS (Refs #82)`):
  this contract's header, section 12 all-checks criterion, completion status,
  commit inventory and round 3 provenance record the passed confirmation.
- This commit (`docs(plans): record deletion of TC-0008 probe leftovers`):
  `docs/plans/TC-0008-agy-subagents.md` updates the Cleanup record and
  Remaining limitations to record the owner-approved deletion of the 34
  leftover paths on 2026-12-03 at 20:16 BRT.
  Its hash is supplied in the Build return, since a commit cannot contain
  its own hash.
- This commit (`docs(plans): distinguish section-3 and activation leftover brain dirs`):
  `docs/plans/TC-0008-agy-subagents.md` clarifies the 14 section-3 versus 17
  activation `brain/` directory split in Footprint, Cleanup and Remaining
  limitations and records that the 14 pre-existing section-3 directories
  were also deleted in the 34-path cleanup.

### Verification evidence

Commands ran offline in this worktree. `<checks>` below is a new temporary
scratch directory outside the repository; `<entry>` is the orchestrator's
saved `renders/` directory beside the supplied probe facts. Python's
`subprocess.run` invoked the render, comparison and scan commands and
asserted their exits and output; no agy command ran in the Build.

```text
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py
  exit 0: PASS, 79 documents; 649 local links (also rerun with this report)
python3 -m unittest discover -s tests -v
  exit 0: Ran 250 tests; OK (skipped=1: optional PyYAML comparison unavailable); no test changes
python3 validators/check_contract.py docs/plans/TC-0008-agy-subagents.md
  exit 0: template 0.4; test-strategy, tdd, solid-ocp, adr
python3 validators/check_dispatch.py units docs/plans/TC-0008-agy-subagents.md
  exit 0: TC-0008.1, TC-0008.2, TC-0008.3 parsed with their dependencies
python3 adapters/render_bootstrap.py --adapter agy --agents-dir <checks>/agy/agents
python3 adapters/render_bootstrap.py --adapter agy-claude --agents-dir <checks>/agy-claude/agents
python3 adapters/render_bootstrap.py --adapter agy-orchestrator --agents-dir <checks>/agy-orchestrator/agents
  each exit 2, invalid choice; each scratch parent directory remains empty
python3 adapters/render_bootstrap.py --adapter codex --agents-dir <checks>/codex/agents
python3 adapters/render_bootstrap.py --adapter claude-code --agents-dir <checks>/claude-code/agents
  each exit 0
 diff -r <entry>/entry-codex/agents <checks>/codex/agents
 diff -r <entry>/entry-claude/agents <checks>/claude-code/agents
  each exit 0, no output: identical bytes
python3 adapters/render_bootstrap.py
  exit 0; stdout saved as <checks>/bare.out
cmp <entry>/entry-bare.out <checks>/bare.out
  exit 0, no output: identical bytes
git --no-pager diff --check
git --no-pager diff --cached --check
  each exit 0, no output
git --no-pager diff --name-only 7097ed5..HEAD
  adapters/agy/README.md
  docs/adrs/ADR-0005-adapters-sharing-a-harness-cli.md
  docs/plans/TC-0008-agy-subagents.md
git --no-pager status --porcelain
  exit 0, empty before this report; checked again after the fourth commit
```

Model-ID scan: Python read every `adapters/*/capabilities.json`, deduplicated
all 12 IDs (including all seven from the three agy maps), and executed
`rg -n -F` with one `-e <ID>` per ID and these exact scope arguments:

```text
--glob !adapters/*/capabilities.json
--glob !docs/plans/**
--glob !docs/history/**
--glob !docs/adrs/ADR-0001-delegation-roles.md
--glob !tests/fixtures/routing-schema1.json
.
```

Exit 1 with empty stdout and stderr: no hits, including in the README and
ADR-0005. No IDs were copied into either document.

Readback reopened all three changed files. A Python byte/text comparison
confirmed at the initial Build that the probe record matched the supplied
`probe-facts.md` except for heading levels (the state-listing correction and
later configuration change are recorded in this fix round), that section 3 stays identical to the entry
commit, that README content outside Subagents stays identical (including
Undo), and that ADR content before Amendments stays identical. The README
and amendment claims were compared with that supplied record: workspace and
added-directory discovery, accepted tiers and inherit, skipped full IDs,
unlisted tier models and failed condition (b) all agree. This is Build
self-readback, not the independent critique. The configuration and cleanup
results above are supplied orchestrator evidence, not Build observations.

### Engineering notes

Outcome 2 changes documentation only, with no dependency, code, test,
validator, adapter fact or generated-file changes. EB-01 through EB-08 are
supported by the scoped diff, source comparison, refusal checks, byte
comparisons and gates. TDD and mutation proof are conditional on outcome 1
and do not apply. Applied `skills/radiant-cycle/SKILL.md` v0.1.6 and
`skills/radiant-delegation/SKILL.md` v0.2.3 from entry revision
`7097ed577d993ac3f1605d10de4000d46d35e532`.

### Remaining limitations

- The global plugin path is unverified, under owner decision 1 (A).
- Whether `tools` restricts a subagent is unverified; outcome 2 needs no
  tools enforcement probe or template.
- All 34 leftover paths beyond `agy conversations clean` (the 14 pre-existing
  section-3 `brain/` directories and the 17 activation `brain/` directories
  with transcripts, plus the implicit file and the two probe logs) were
  later deleted with owner approval on 2026-12-03 at 20:16 BRT; see the
  Cleanup record above.
- Independent critique round 1 is recorded below. Owner acceptance, push
  and the Build PR remain with the orchestrator. The PR must carry assignee `faelplg`, exactly one type
  label (`docs`) and `Closes #82`. The living-page follow-up issue remains
  for the orchestrator under section 6; no re-probe issue is requested.

### Learn Back candidate

The parent event alone does not establish a subagent's effective model.
TC-0008.1's transcript fields distinguish tier resolution from the adapter's
full-ID mapping. The finding is recorded here and in the scoped adapter
README and ADR amendment; no additional shared-process change is proposed.

### Provenance

- Build TC-0008.2: role `radiant-dev`; capability `standard`; harness
  `codex`; full model ID `gpt-6.1-sol`, confirmed from this session's local
  `turn_context.model`; state `DONE`. Dispatch identifier: not supplied.
  Usage metric: absent from the Build return; the active round has not yet
  emitted its final token and duration counters.
- TC-0008.1: supplied orchestrator probe record above; not rerun by Build.
- TC-0008.3 independent critique, round 1: done on 2026-12-03 around
  19:40-19:50 BRT; role `radiant-verifier`; capability `deep`; harness `agy`;
  full model ID `gemini-4-neon-high`, confirmed in its transcript. Command:
  `agy --model gemini-4-neon-high --mode plan --settings <session-only trust file>`.
  Launched by the orchestrator in the Build worktree, read-only; brief at
  `/tmp/tecbot-wave1/tc0008-run/crit-brief.md`. Verdict: `PASS WITH FIXES`,
  with one minor finding (the updater lock), fixed in `4a33cdd`. Every
  other check of the brief passed: outcome re-derived as 2, 15+ record facts
  matched raw evidence, README and ADR claims confirmed, scope, activation,
  gates, byte comparison, repository rules, HOLD and FAIL.
  This is the orchestrator's supplied critique record, not a Build verdict.
- TC-0008.3 independent critique, round 2: done on 2026-12-03 around
  20:00-20:06 BRT (America/Sao_Paulo), on `417c536`; role `radiant-verifier`;
  capability `deep`; harness `agy`; full model ID `gemini-4-neon-high`,
  confirmed in its transcript. Command:
  `agy --model gemini-4-neon-high --mode plan --settings <session-only trust file>`.
  Launched by the orchestrator in the Build worktree, read-only; brief at
  `/tmp/tecbot-wave1/tc0008-run/crit2-brief.md`. Verdict: `PASS WITH FIXES`,
  four minor findings: preamble versus section 16; the no-second-round
  sentence and early section 11 checkbox; missing conjunction in cleanup;
  and Changed inventory behind HEAD. All four were verified by the
  orchestrator and fixed in `2a15bcb`. Round 2 first confirmed the
  round 1 updater-lock fix: the true set difference is 20 new paths and
  the lock already existed before the probes. It re-derived outcome 2
  from raw evidence; validators, 250 tests, three agy refusals, byte
  comparisons, model-ID scan, README and ADR, scope and repository rules
  all passed. This is the orchestrator's supplied critique record, not a
  Build verdict.
- TC-0008.3 independent critique, round 3: done on 2026-12-03 around
  20:09-20:13 BRT (America/Sao_Paulo), on `2a15bcb`; role `radiant-verifier`;
  capability `deep`; harness `agy`; full model ID `gemini-4-neon-high`,
  confirmed in its transcript. Command:
  `agy --model gemini-4-neon-high --mode plan --settings <session-only trust file>`.
  Launched by the orchestrator in the Build worktree, read-only; brief at
  `/tmp/tecbot-wave1/tc0008-run/crit3-brief.md`. Verdict: `PASS`, no findings.
  It confirmed all four round 2 fixes and re-ran validators, 250 tests,
  refusals, byte comparisons, model-ID scan, scope and repository rules.
  This is the orchestrator's supplied critique record, not a Build verdict.

### Fix round 1

The orchestrator verified the independent critique's minor state-listing
finding by a set difference of the before and final listings. `4a33cdd`
corrects that record and the cleanup limitations, records the unrelated
later settings change and records TC-0008.3 round 1. Cleanup counts and the
selected outcome remain unchanged. Only this contract changes.

Verification commands for this fix round:

```text
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py
python3 validators/check_contract.py docs/plans/TC-0008-agy-subagents.md
python3 validators/check_dispatch.py units docs/plans/TC-0008-agy-subagents.md
git --no-pager diff --check
git --no-pager diff --cached --check
git --no-pager diff --name-only 7097ed5..HEAD
git --no-pager status --porcelain
```

All validators and whitespace checks exit 0. The entry-to-HEAD diff retains
only the three outcome 2 paths. Final status is checked after committing;
the Build return records the commit hash and clean-worktree result.

### Fix round 2

The four minor findings from TC-0008.3 round 2 were corrected in `2a15bcb`.
The routing preamble now permits the required section 16 evidence and
provenance, the cleanup conjunction and commit inventory are corrected,
and the status and unchecked section 11 criterion recorded the then-pending
post-fix verifier confirmation, now passed in round 3. Probe facts and outcome 2 are unchanged.
Only this contract changes. The same validator, whitespace and scope checks
listed for fix round 1 pass for this round; final clean status is checked
after committing. The full unit suite is left to the orchestrator, as the
round 2 fix brief permits.

# 17. Completion rule

> **Do not declare DONE because the code looks right. Declare DONE only when the observable criteria, the applicable engineering and the verification evidence converge.**

# 18. Owner decisions

Source of entries 1 to 7: the owner's message in chat of 2026-12-03 at
19:10 BRT (America/Sao_Paulo), quoted verbatim: "Faça o recomendado" ("Do
the recommended option."). It answers the seven questions below, choosing
the recommended option (A) of each. Each entry quotes that message with its
translation and states the contract impact as the chosen option already
states it. Every answer matches the recommendation, so no other section of
this contract changes. These answers do not authorize the Build and do not
activate the contract; Build authorization and activation are recorded
separately when the owner gives them.

1. **`2026-12-03`:** When and by whom a global-plugin probe runs, and whether
   it may write `~/.gemini/config/plugins/`: option (A), no global probe.
   "Faça o recomendado" ("Do the recommended option.") **Contract impact:** nobody writes under
   `~/.gemini/config/`; TC-0008.1 relies on the workspace and `--add-dir`
   runs and on `agy plugin validate` (section 11); the global plugin path is
   recorded as unverified; the steps of option (B) are not run, so the
   exception for them in section 4 does not apply.
2. **`2026-12-03`:** One contract with both outcomes, or a probe-only
   contract first: option (A), this contract with both outcomes.
   "Faça o recomendado" ("Do the recommended option.") **Contract impact:** units TC-0008.1 to
   TC-0008.3 of section 4 stand; TC-0008.1 re-runs the decisive probes at
   activation and selects the outcome by the rule of section 5; the Build
   applies only that outcome's list; one PR closes #82.
3. **`2026-12-03`:** What "per-agent model" must prove: option (A), strict.
   "Faça o recomendado" ("Do the recommended option.") **Contract impact:** condition (b) of the
   outcome selection rule in section 5 requires each subagent to run on
   exactly the full ID its adapter maps its capability to, as its transcript
   records; under the planning evidence of section 3, outcome 2 applies.
4. **`2026-12-03`:** The shape of the rendered output for `agy`: option (A),
   flat `.agents/agents/` files loaded with `agy --add-dir`.
   "Faça o recomendado" ("Do the recommended option.") **Contract impact:** if outcome 1 holds, the
   data shape of section 5 applies; `adapters/render_bootstrap.py` and
   `validators/` stay read-only (section 4); siblings follow the sibling
   policy of section 5.
5. **`2026-12-03`:** Whether the orchestrator opens a follow-up re-probe
   issue when #82 closes under outcome 2: option (A), no follow-up issue.
   "Faça o recomendado" ("Do the recommended option.") **Contract impact:** under outcome 2 the Build
   PR closes #82 and no re-probe issue is opened; the probe recipe stays in
   section 11.
6. **`2026-12-03`:** What outcome 2 records outside this contract: option
   (A), the `adapters/agy/README.md` "Subagents" section and one dated entry
   in ADR-0005 "Amendments". "Faça o recomendado" ("Do the recommended option.") **Contract
   impact:** the outcome 2 paths of section 4 and the texts of section 5;
   the orchestrator tracks the living pages as a follow-up issue, as
   `AGENTS.md` asks.
7. **`2026-12-03`:** Cleanup of the planning probe conversations: option
   (A), the orchestrator cleans them together with TC-0008.1's.
   "Faça o recomendado" ("Do the recommended option.") **Contract impact:** the cleanup step of
   section 11 runs `agy conversations clean --dry-run`, then `--yes`, on
   exactly the IDs recorded in section 3 and in TC-0008.1's listings, a
   write to the CLI's runtime state only, and records what remained.

### Questions as asked

The questions and options stay as the record of what was asked; the chosen
option of each is marked.

1. **When and by whom a global-plugin probe runs, and whether it may write
   `~/.gemini/config/plugins/`.** The only documented global path is
   `~/.gemini/config/plugins/<plugin-name>/agents/<name>.md`. Planning found
   no flag that loads a plugin from an arbitrary path, but `--add-dir` loads
   an added directory's `.agents/agents/`, and `agy plugin validate` reads a
   plugin "the way the plugin loader reads it" without installing it.
   - (A) **Chosen on 2026-12-03.** No global probe. TC-0008.1 relies on the workspace and `--add-dir`
     runs and on `agy plugin validate`; the global plugin path is recorded
     as unverified. Consequence: no write under `~/.gemini/config/`; the
     refusal of full IDs in `model` is shown both by behavior (workspace
     agents) and by the loader check (plugin agents), so a global plugin
     would not change condition 2; outcome 1, if it ever holds, ships the
     `--add-dir` shape of question 4 (A).
   - (B) The orchestrator runs a gated global probe after the owner's
     explicit yes, as one step of TC-0008.1, with a separate plugin
     `$STATE/global-plugin` named `radiant-tc0008-global` that holds only
     two agents, `model: flash` and `model: inherit`, since a full-ID agent
     fails validation and would only be skipped:
     `ls -la ~/.gemini/config/config.json` (if it is a link into the Nix
     store, home-manager owns it: stop on HOLD);
     `config_snapshot` of section 11 and `agy plugin list --json`, saved; `test ! -e ~/.gemini/config/plugins/radiant-tc0008-global`;
     `agy plugin validate "$STATE/global-plugin" --json`, which must exit 0
     before anything is installed; `agy plugin install "$STATE/global-plugin"`
     (if it refuses a local path or the plugin, stop and record the
     refusal: copying files into the folder by hand is not part of this
     option); `agy plugin list --json`; one `agy -p` run that invokes the
     two agents, read from their transcripts;
     `agy plugin uninstall radiant-tc0008-global`; the snapshot and the
     plugin list again, each equal to its pre-install value, or the
     difference recorded and reported to the owner. Consequence: it may touch
     `~/.gemini/config/plugins/radiant-tc0008-global/` and the plugin
     enablement the CLI seeds into `~/.gemini/config/config.json`; it is
     undone only through `agy`'s own commands; it proves the global path,
     not condition 2.
   - (C) The owner runs (B) directly and gives the orchestrator the output.
     Consequence: no agent writes the owner's configuration; the record
     depends on a pasted transcript.
   - Recommendation: (A). The `--add-dir` path avoids every global write,
     and the global path cannot change the result of condition 2.
2. **One contract with both outcomes, or a probe-only contract first.**
   - (A) **Chosen on 2026-12-03.** This contract, with both outcomes: TC-0008.1 re-runs the decisive
     probes at activation and selects the outcome; the Build applies only
     that outcome's list. Consequence: one review, one activation and one PR
     that closes #82; the writable list holds both outcomes and the record
     narrows it; under the planning evidence the Build is two document
     edits.
   - (B) Probe-only now: this contract records the evidence and outcome 2's
     documents; if a later probe passes, a new contract plans outcome 1.
     Consequence: a shorter contract without the outcome 1 design; a second
     planning round only if `agy` changes.
   - (C) No Build: the orchestrator comments the section 3 evidence on #82
     and closes it once this contract merges. Consequence: fastest; the
     adapter README keeps saying rendering awaits a separate issue, which
     becomes false, and no re-probe happens at activation.
   - Recommendation: (A). It meets #82 as written in one pass and keeps the
     outcome 1 design reviewed in case TC-0008.1 sees a newer `agy`.
3. **What "per-agent model" must prove, given that the format takes only a
   tier.**
   - (A) **Chosen on 2026-12-03.** Strict: each profile runs as a subagent on exactly the full ID that
     its adapter's `capabilities.json` maps the profile's capability to, as
     its transcript records. Consequence: matches #82's acceptance ("with the
     model of each capability"), the delegation skill's "full model ID
     resolved by the adapter" and the Claude Code README's "Aliases are not
     used, so the evidence identifies the effective model"; under the
     planning evidence condition 2 fails and outcome 2 applies.
   - (B) Tier: each profile runs on a model of its own, set per profile by a
     tier, and the provenance records the effective ID from the transcript.
     Consequence: needs a capability-to-tier map that no adapter fact holds,
     so a new `provides.json` key, a validator and renderer change and an
     ADR, beyond #82's scope; the effective models are unlisted IDs that
     `capabilities.json` does not name; `agy-claude` and `agy-orchestrator`
     profiles would run on whatever a tier resolves to, a Gemini model under
     the Gemini parents probed and unverified under Claude or Orchestrator
     parents, never their own map's IDs, so the harness name would no longer
     reliably tell the vendor (#64).
   - (C) Different from the parent's only: any per-agent model is enough,
     including a tier, with no fixed mapping. Consequence: weaker than (B)
     with the same costs; provenance cannot be predicted from the adapter.
   - Recommendation: (A). Radiant's model-per-capability property and its
     provenance rest on full IDs; a tier would hide the model that runs.
4. **The shape of the rendered output for `agy`.** Relevant only if
   outcome 1 holds. Which siblings join follows the sibling policy of
   section 5 under every option.
   - (A) **Chosen on 2026-12-03.** Flat `.agents/agents/` files: `subagents` is `{template:
     "agent.template.md", extension: ".md", read_access: <verified tools
     line>}`; the user renders with `--agents-dir <dir>/.agents/agents`
     into a directory the user chooses, and the operator launches
     `agy --add-dir <dir>`; each joined adapter renders into its own
     `<dir>`. Consequence: no
     renderer or validator change and no global write; one more launch flag
     for the operator and for faelplg/demerzel#60; the six names are shared,
     so one directory per adapter.
   - (B) A global plugin: `plugin.json` plus `agents/`, rendered into or
     installed under `~/.gemini/config/plugins/`, as #82's example "a plugin
     folder passed through `--agents-dir`" suggests. Consequence: the
     renderer must also write `plugin.json`, which it cannot today, so
     `adapters/render_bootstrap.py` becomes writable; installing writes the
     owner's global configuration and its enablement state; the subagents
     load in every session.
   - (C) A consumer's workspace `.agents/agents/`. Consequence: rendered
     files with this checkout's absolute paths land in each consumer
     repository, which [integration](../integration.md) keeps free of Core
     copies.
   - Recommendation: (A). It uses the path the probes verified and the
     renderer as it is.
5. **Whether the orchestrator opens a follow-up re-probe issue when #82
   closes under outcome 2.** Issue #82 already settles the Build when a
   condition does not hold, which is the planning result: record the
   finding, keep `subagents: null` and close #82 with the evidence. The open
   choice is only whether the limitation stays tracked.
   - (A) **Chosen on 2026-12-03.** No follow-up issue. Consequence: nothing stays open; a later `agy`
     that accepts full IDs is caught only if someone re-probes, with the
     recipe of section 11.
   - (B) The orchestrator opens a follow-up issue to re-probe the `model`
     field on a later `agy` release, assigned and labeled by the global
     rules and added to `lab.fael.tech`. Consequence: the upstream
     limitation stays tracked; the issue has no date or trigger of its own.
   - Recommendation: (A). The recipe stays in this contract, and an issue
     without a trigger would sit open.
6. **What outcome 2 records outside this contract.** Two statements become
   stale when #82 closes: `adapters/agy/README.md:67` ("Agent templates and
   rendering await a separate issue") and ADR-0005 `:55` ("rendering waits
   for a separate subagent follow-up").
   - (A) **Chosen on 2026-12-03.** The README "Subagents" section, rewritten as section 5 proposes,
     and one dated entry in ADR-0005 "Amendments". Consequence: both
     statements stay true; operators read the reason where they look for
     subagents; AGENTS.md then asks the orchestrator to track the living
     pages as a follow-up issue.
   - (B) The README only. Consequence: ADR-0005 keeps pointing to a
     follow-up that has closed.
   - (C) This contract only. Consequence: both statements become false.
   - Recommendation: (A).
7. **Cleanup of the planning probe conversations.** The planning runs left
   14 conversations under `~/.gemini/antigravity-cli/` (section 3).
   - (A) **Chosen on 2026-12-03.** The orchestrator cleans them together with TC-0008.1's, through
     `agy conversations clean --dry-run` and then `--yes` on exactly the
     IDs recorded in section 3 and in TC-0008.1's listings, parent and
     subagent IDs alike, and records what remained. Consequence: a write to the
     CLI's runtime state, not its configuration, as TC-0007 did; brain
     directories may remain, as TC-0007 saw.
   - (B) Leave them, as TC-0007's planning did. Consequence: about a dozen
     small conversations stay in the owner's history.
   - Recommendation: (A), with the same limits as TC-0007 section 11.
