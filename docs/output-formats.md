# Validator output, verdicts and unit reports

Radiant defines three schema 1 formats. Python 3.9+ and the standard library
validate them; no JSON Schema package is needed. These tables and
`validators/validator_output.py` and
`validators/record_formats.py` define the formats.
The commands are read-only: they do not record verdicts, compute digests,
change pins or authorize work.

## Validator result

All four validators accept `--json`. A result goes to stdout with nothing on
stderr, exit 0 for `PASS` and 1 for `HOLD` or `FAIL`. Usage errors retain
argparse text on stderr and exit 2, without a result document. Dispatch
accepts the option before or after its subcommand; the project and contract
validators accept it anywhere among their arguments. The repository validator
accepts only `--json`; any other argument exits 2.

```sh
python3 validators/check_repository.py --json
python3 validators/check_project.py --json <project-root>
python3 validators/check_contract.py <contract> --json
python3 validators/check_dispatch.py --json routing docs/routing.example.json
python3 validators/check_dispatch.py units <contract|-> --json
```

```json
{
  "format": "validator-result",
  "schema": 1,
  "validator": "check_dispatch.py",
  "command": "routing",
  "status": "FAIL",
  "findings": [
    {
      "id": "dispatch.routing.harness-without-adapter",
      "severity": "error",
      "location": {"path": "routing.json", "line": null},
      "message": "rule 'docs-only': harness without an adapter 'unknown-harness'"
    }
  ],
  "data": null
}
```

| Field | Rule |
| --- | --- |
| `format` | Exactly `validator-result` |
| `schema` | Integer `1`, never a boolean |
| `validator` | `check_repository.py`, `check_project.py`, `check_dispatch.py`, `check_contract.py` |
| `command` | `units`, `routing`, `verdict` or `report` for dispatch; `null` otherwise |
| `status` | `PASS` iff no finding is an `error`; otherwise `HOLD` for project and `FAIL` for the others |
| `findings` | Ordered list, in default output order; empty on success today |
| `findings[].id` | One id from this validator's catalog below; several findings may share it |
| `findings[].severity` | `error` or `warning`; current validators produce only errors; warnings alone keep `PASS` |
| `findings[].location` | `null`, or exactly `{path, line}`; `path` is non-empty text; `line` is a positive integer, never a boolean, or `null` |
| `findings[].message` | Non-empty text, exactly the default message without the `FAIL:` or `HOLD:` prefix |
| `data` | `null` unless `PASS`; successful data is described below |

Successful data:

| Validator | `data` |
| --- | --- |
| Repository | `{documents: n, links: n}`, non-negative integer counts |
| Project | `{revision: <full commit>, stack_pack: <id or null>}` |
| Dispatch units | Exactly `{units: [...]}`, with a list of objects |
| Dispatch routing | Exactly `{schema, rules, default}`: integer schema 1 or 2, a list of rule objects and a non-empty list of default objects with string `harness` fields; parsed schema 1 or folded schema 2 with `use` candidates, as [routing](routing.md) defines |
| Dispatch verdict | Parsed verdict document |
| Dispatch report | Parsed report block |
| Contract | Exactly `{template_version: <string or null>, practices: [strings]}`, as the [validator README](../validators/README.md) defines |

`validate_result(data)` returns error strings, or `[]` for valid data. It
refuses missing and unknown top-level or finding keys, malformed locations,
unknown ids or severities, and command/status/validator mismatches. `HOLD`
is legal only for project; `FAIL` is legal only for the other validators.
A failed result cannot carry non-null data. Successful payload checks cover
repository counts, project revision/stack pack, units and routing shapes,
verdicts, reports and contract version/practices. Units and routing checks
are shallow: they validate the table's containers and types without rerunning
unit or routing policy validation. Verdict and report payloads reuse their
full validators; verdict profiles come from this checkout's `agents.json`,
as in the dispatch command. Missing/unreadable or invalid JSON profile input
also makes a verdict result invalid.

The shared renderer prints keys in the table's order, with
`json.dumps(..., ensure_ascii=False)` and one trailing newline. Finding keys
are `id`, `severity`, `location`, `message`; location keys are `path`, `line`.
Both output modes use the same findings and messages.

## Finding id catalog

| Validator | Id | Check family |
| --- | --- | --- |
| Repository | `repository.delegation` | Registry profiles, capabilities, roles, global adapter pointers |
| | `repository.dispatch` | Adapter declarations, routing example, template units |
| | `repository.practices` | Cards, index, card form, template practice ids |
| | `repository.contracts` | Radiant Task Contracts |
| | `repository.portability` | Personal paths in portable source |
| | `repository.links` | Links outside the repository, broken links, missing anchors |
| | `repository.constitution` | Single normative Constitution |
| | `repository.records` | Verdict and report examples |
| | `repository.aborted` | Error that stops the check; earlier collected errors are discarded |
| Project | `project.checkout` | Incomplete checkout, wrong Git root, failed Git call |
| | `project.map` | Escaping, unreadable, malformed, repeated or unknown map fields |
| | `project.pin` | Invalid full commit or checkout/pin mismatch |
| | `project.clean` | Local checkout changes |
| | `project.path` | Invalid, escaping, missing or mistyped map path |
| | `project.profile` | Profile reading and stack pack declaration |
| Dispatch | `dispatch.input` | Unreadable or invalid JSON input, or unreadable/invalid Radiant dependency |
| | `dispatch.units` | Missing/repeated block, restricted YAML, unit rules |
| | `dispatch.routing` | All routing content errors except the adapter case |
| | `dispatch.routing.harness-without-adapter` | Candidate with no adapter, in either schema |
| | `dispatch.verdict` | Verdict content rules |
| | `dispatch.report` | Report block and content rules |
| Contract | `contract.input` | Unreadable contract, explicit Profile or Radiant file |
| | `contract.content` | All contract rules, including Profile / Project practices rows |

The adapter id comes from the candidate check where the message is built.
An invalid rule id containing `harness without an adapter` still gets
`dispatch.routing`. `validate_routing` keeps returning plain strings in the
same order. Repository routing errors remain `repository.dispatch`.

### Locations

| Validator | Location rule |
| --- | --- |
| Repository | Checks built about a known file carry its repository-relative POSIX path and `line: null`: registry, global block, routing example, template, cards, index, card form, contracts, records, portability and links |
| Repository | Finished strings returned by `adapter_facts.py`, the Constitution check and aborted checks use `null`; no path is parsed out of a message |
| Project | Map, pin and path findings use `{path: ".radiant.json", line: null}`, relative to the consumer project |
| Project | Profile findings use the `engineering_profile` value as written in the map, after path validation; checkout and clean findings use `null` |
| Dispatch | Content and input failures use the command-line path as given, `-` for stdin, or `default_routing()`'s path when omitted |
| Dispatch | Only an input `JSONDecodeError` supplies its integer `lineno`; every other line is `null`, including restricted YAML errors, whose block-relative line stays in the message |
| Dispatch | Failures reading Radiant dependencies use `null` |
| Contract | Content findings use the contract path as given, or `-`, and `line: null`; Profile content rows still locate the contract |
| Contract | Input failures use the failing contract or explicit Profile path as given and `line: null`; Radiant dependency failures use `null` |

## Verdict

A verdict judges another author's work. See the
[verdict example](verdict.example.json). `validate_verdict(data, profiles)`
takes parsed JSON and profile names from `agents.json`, returning error
strings or `[]`. All required fields must be present, including nullable
ones; unknown keys are refused at every level.

| Field | Rule |
| --- | --- |
| `format`, `schema` | Exactly `verdict`, integer `1` (never boolean) |
| `verdict` | `PASS`, `HOLD`, `FAIL` |
| `by` | `orchestrator`, `human`, or a profile from [agents.json](../skills/radiant-delegation/agents.json) |
| `subject` | Exactly `contract`, `unit`, `revision`, `report_sha256` |
| `subject.contract` | `TC-` and four ASCII digits |
| `subject.unit` | `null` for the contract, or `TC-0000.N` of that contract, with positive N and no leading zero |
| `subject.revision` | Full commit, 40 or 64 lowercase hex characters |
| `subject.report_sha256` | `null`, or 64 lowercase hex characters, the report digest Demerzel's `collect` computes |
| `reasons` | List of findings, with required `id`, `severity`, `location`, `message` and optional `fix_target`; no other keys |
| `reasons[].id` | Token matching `[A-Za-z0-9][A-Za-z0-9._-]*`, such as `F1` or a validator id |
| `reasons[].severity` | `error` or `warning` |
| `reasons[].location` | Same exact nullable `{path, line}` shape as validator findings, with non-empty path and positive non-boolean integer or null line |
| `reasons[].message` | Non-empty text |
| `reasons[].fix_target` | Omitted when absent; never `null`; one of `Frame`, `Challenge`, `Spec`, `Design`, `Plan`, `Task Contract`, `Procedure`, `Verification Rule`, `Knowledge`, `Context`, `Operational Memory` |

`PASS` permits no error reason. `HOLD` requires at least one error naming
the decision the judge cannot make; `FAIL` requires at least one error naming
nonconformance. A critique needing fixes is `FAIL` with error reasons and
`fix_target`, followed by confirmation of each fix before `PASS`. Nits are
warnings on `PASS`. There is no `PASS_WITH_FIXES` value.

A verdict has no model ID or timestamp. The model belongs to the report's
provenance; the recording time belongs to Demerzel's `at`.

```sh
python3 validators/check_dispatch.py verdict docs/verdict.example.json
python3 validators/check_dispatch.py verdict - --json < docs/verdict.example.json
```

## Unit report

The author's own status is `DONE`, `HOLD` or `FAIL`. A Completion report
starts with one fenced `yaml radiant-report` block in the
[restricted YAML](../contracts/README.md#execution-units), followed by section
16's prose. See the [report example](report.example.md).

| Field | Rule |
| --- | --- |
| block | Exactly one `radiant-report` block in the file |
| keys | Exactly `contract`, `unit`, `status`, `revision`, `changed`, `checks`, `reasons` |
| `contract` | `TC-` and four ASCII digits |
| `unit` | Required non-null `TC-0000.N` belonging to `contract`, positive N without a leading zero |
| `status` | `DONE`, `HOLD`, `FAIL` |
| `revision` | Text matching `[0-9a-f]{40}` or `[0-9a-f]{64}` |
| `changed` | List of relative normalized paths, following `writes`: no absolute path, empty segment, `.`, `..`, `./` or `//`; a trailing directory slash is permitted; list may be empty |
| `checks` | List of mappings with exactly `command` (non-empty text) and `exit` (integer, never boolean); list may be empty |
| `reasons` | List of non-empty texts, non-empty for `HOLD` and `FAIL`; may be empty for `DONE` |

`extract_report_block(markdown)` returns text, `None` without a block, or
raises `ValueError` for multiple blocks. `validate_report(data)` accepts the
parsed restricted YAML value and returns error strings or `[]`. Unknown or
missing keys are refused; errors identify fields and list positions.

The `report` command rejects no block, multiple blocks and invalid restricted
YAML, retaining its block-relative line in the message. Authoring rules,
checked by the orchestrator rather than the validator: the block comes
first, its status equals `### Status`, `revision` is double quoted, and
`changed` fits the unit's `writes`. The validator neither reads the contract
nor judges Markdown outside the block. Quoting the revision is necessary
because restricted YAML refuses unquoted digit-leading values and cannot
distinguish a quoted commit from an unquoted letter-leading one.

```sh
python3 validators/check_dispatch.py report docs/report.example.md
python3 validators/check_dispatch.py --json report - < docs/report.example.md
```

Verdict and report commands use the units protocol: parsed value on stdout
and exit 0, or `{"errors": [messages]}` on stdout and exit 1. With `--json`
they use the validator result and `dispatch.verdict` / `dispatch.report`
findings. The repository gate validates both examples; no gate requires
consumer verdicts or reports.

## Compatibility and versioning

Without `--json`, default bytes, streams and exit codes remain the entry
revision's on the same tree and input. Repository success prints
`PASS: {documents} documents; {links} local links.`; content failure prints
`FAIL:` then one finding per line on stderr; aborted checks print only
`FAIL: {message}`. Project success prints
`PASS: Radiant {revision}; pin and paths checked. Task authorization is separate.`
with optional ` Stack pack: {id}.`; the first divergence prints
`HOLD: {message}` on stderr. A failed Git call uses its stripped stderr.
Dispatch and contract print their successful data or `{"errors": [messages]}`.
Usage text may change to list options and commands, retaining exit 2. The
repository validator previously ignored arguments; unknown arguments now exit
2. CI and documented callers use no arguments.

Readers ignore unknown keys. Optional keys and new finding ids preserve
`schema: 1`. Removing or renaming keys, changing meaning, or adding a status,
severity or verdict value requires `schema: 2`. Radiant's validators remain
strict for verdicts and reports written by agents at the same pin.

Consumers see no change until they explicitly bump their pin. Existing
Demerzel text/JSON readers remain compatible after a bump without using
`--json`. [Demerzel #36](https://github.com/faelplg/demerzel/issues/36) stores
verdicts as Radiant defines them and may validate them through the pinned
commands. Its proposed `accepted|rejected` becomes `PASS|HOLD|FAIL`; report
digests and recording timestamps remain Demerzel's responsibility. Radiant
does not add storage, backend hooks or record commands.

### Note for Demerzel

After an explicit pin bump, [Demerzel #36](https://github.com/faelplg/demerzel/issues/36)
can use the pinned validators for these four capabilities:

- `check_project.py --json` exposes `data.revision`, so `checkProject` can
  read the checked pin without matching the default PASS line.
- `check_dispatch.py --json routing` exposes
  `dispatch.routing.harness-without-adapter`, so `checkRouting` can stop
  matching the `NO_ADAPTER` message phrase.
- `demerzel record` can validate a verdict through
  `check_dispatch.py verdict -`, using `PASS`, `HOLD` and `FAIL`, and check
  `subject.report_sha256` against the collected report digest.
- `collect` can read the report status through `check_dispatch.py report -`.

Demerzel owns recording and digest comparison; Radiant defines and validates
these formats without storing records or changing consumer pins.
