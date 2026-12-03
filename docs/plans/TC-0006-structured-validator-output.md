# Radiant Task Contract - Radiant - Demerzel synergy / structured validator output

**Contract ID:** `TC-0006`\
**Template version:** `0.4`\
**Project:** `radiant`\
**Iteration:** `Demerzel synergy milestone, issue #36`\
**Status:** `ready` - proposal, not activated; the owner approved the wave order, and the Build still needs the owner's yes on this contract and the answers of section 18\
**Owner:** `Fael (human); Build by an authorized agent`\
**Risk tier:** `2` - the change reaches `validators/check_project.py` and `validators/check_dispatch.py`, the pin and dispatch gates Demerzel calls through its pin and parses by their exact output, `validators/check_repository.py`, the CI gate of every Radiant change, and it defines the verdict format faelplg/demerzel#36 will store as Radiant defines it\
**Capability:** `default`\
**Engineering Baseline:** `Radiant Engineering Baseline v0.1`\
**Engineering Profile:** `none`\
**Entry commit:** `5c63d28878a0bf9869258946377a79a3c3820c61`, which is also the planning baseline of section 3\
**Tracking:** [issue #36](https://github.com/faelplg/radiant/issues/36), sub-issue of epic [#30](https://github.com/faelplg/radiant/issues/30), milestone "Demerzel synergy" (due 2026-12-11); the consumer is [faelplg/demerzel#36](https://github.com/faelplg/demerzel/issues/36), which records verdicts by reading the format defined here; related [#29](https://github.com/faelplg/radiant/issues/29) (the `agy` adapter, planned in parallel as TC-0007) and [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60)

Routing: the Build runs as `radiant-dev` at `standard`, the build tier, on
the Codex harness. The independent critique runs as `radiant-verifier` at
`deep`, on a model from a vendor different from the Build's, as section 11
defines. Model IDs go only in the provenance lines of the Completion report,
as [radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance)
requires.

Activation: none yet. The owner answers the questions in
[section 18](#18-owner-decisions) and authorizes the Build; the activation
commit then records the answers in section 18, amends the sections each
answer names when it is not the recommended option, records the Demerzel
commit of section 3 and moves the contract out of `ready`. If `main` has
moved past the entry commit by then, in particular if TC-0007 has landed an
`agy` adapter, the activation records the new entry commit and captures the
baseline of section 3 again at it before the Build starts.

## 1. Objective

> **`check_repository.py`, `check_project.py` and `check_dispatch.py` accept `--json` and then print one documented, tested validator result (status, and findings with id, severity, location and message); without `--json` each prints the same bytes, on the same streams, with the same exit code as at the entry commit; and Radiant defines, documents and tests a verdict format for critique and validation (`PASS`, `HOLD`, `FAIL` with reasons) and a unit report format, both validated by Radiant so that faelplg/demerzel#36 can store verdicts with no format of its own.**

## 2. Why this task exists

**Source plan/spec:**

- [Issue #36](https://github.com/faelplg/radiant/issues/36): goal, scope and
  acceptance ("Schemas documented and tested. Text output stays the default
  and unchanged."). Its comment records the owner's decision of 2026-11-17
  that faelplg/demerzel#36 reads the verdict format defined here and that
  #36 lands first.
- [faelplg/demerzel#36](https://github.com/faelplg/demerzel/issues/36):
  "Demerzel stores it as Radiant defines it and has no format of its own".
  Its body proposes `demerzel record <id> --verdict accepted|rejected --by <role>`
  and `status --json` with `verdicts: [{ by, verdict, digest, at }]`, where
  `digest` is the report digest `collect` computes. Question 3 of section 18
  reconciles those words with the `PASS`, `HOLD`, `FAIL` of #36.
- [Epic #30](https://github.com/faelplg/radiant/issues/30), track 2:
  "structured validator output, verdict and report formats".
- [Constitution, operational states](../../constitution/CONSTITUTION.md#5-operational-states):
  `DONE`, `HOLD` and `FAIL` for the end of an execution, and the `fixTarget`
  layers a finding names.
- [radiant-delegation](../../skills/radiant-delegation/SKILL.md#return): the
  Build returns the Completion report of section 16 of the template, written
  to `.radiant/reports/<id>.md` in backend dispatch; the verifier "returns
  findings with evidence" and, after fixes, "confirms each fix before looking
  for new findings".
- [TC-0005](TC-0005-single-source-harness-facts.md): the shape, depth and
  compatibility method this contract follows, including byte comparisons
  against the entry commit and a read-only probe of Demerzel's readers.

**Hypothesis or risk reduced:**

- Today a consumer learns the result of a Radiant validator by matching
  text: Demerzel finds `PASS: Radiant <commit>;` on stdout and `HOLD:` on
  stderr for `check_project.py`, and decides "harness without an adapter" by
  searching the phrase inside `check_dispatch.py`'s error strings, which
  "carry no code" (`src/radiant/validators.ts:25-28`). A verdict of a
  critique exists only as prose in a session; TC-0005's provenance records
  "PASS WITH FIXES" and "PASS with three nits", words no reader can rely on.
  One result format with stable finding ids, plus a verdict and a report
  format that Radiant validates, lets Demerzel and other consumers read
  outcomes without parsing prose, and lets Demerzel #36 store verdicts
  without defining a format.
- What would refute it: the structured output cannot be added without
  changing a byte of the default output for some input, or a finding cannot
  get a stable id without changing a message that a consumer matches. The
  Build then stops on HOLD instead of changing the default output or a
  message.

## 3. Inputs

The agent may assume as input:

- the documents in section 2, [the validators README](../../validators/README.md),
  [integration](../integration.md#demerzel-boundary),
  [routing](../routing.md), [verification](../verification.md) and
  [execution units](../../contracts/README.md#execution-units), whose
  restricted YAML the report block of section 5 uses;
- `validators/check_repository.py`, `validators/check_project.py`,
  `validators/check_dispatch.py`, `validators/check_contract.py`,
  `validators/dispatch_formats.py`, `validators/radiant_yaml.py` and their
  tests, as the code, output and test style to follow;
- [agents.json](../../skills/radiant-delegation/agents.json), for the
  profile names a verdict's `by` accepts;
- Demerzel, read-only, at the commit the activation records. Planning read
  `67215da9f0b0c5b1beca1451f161872ff7d62645` with `git show`; Demerzel's
  `.radiant.json` pins Radiant at
  `93d61c0e1f39025e55cc10049cc82c9854c04434`. Under question 9 of section
  18, the Build reads Demerzel only with
  `git -C <checkout> show <commit>:<path>`, and the request supplies the
  checkout's absolute root; the contract does not carry it, because the
  repository check refuses personal paths.

Do not infer missing inputs that would materially change the solution.

### Baseline of the current output

Captured on the entry commit with Python 3.14, from the worktree root, on
2026-12-03. `<tmp>` stands for a temporary directory. Every line ends with
one newline. "Stream" is where the bytes go; the other stream is empty.

`check_repository.py` has no argument parser: it ignores every argument,
including `--json`.

| Case | Command | Exit | Stream | Bytes |
| --- | --- | --- | --- | --- |
| R1 pass | `python3 validators/check_repository.py` | 0 | stdout | `PASS: 69 documents; 533 local links.` (37 bytes; the counts follow the tree) |
| R2 pass, argument ignored | `python3 validators/check_repository.py --json` | 0 | stdout | the same 37 bytes as R1 |
| R3 content errors, in a `git archive` copy with `docs/x.md` linking to `missing.md` and the first schema 2 rule of `docs/routing.example.json` resolving to `nope` | `python3 -B validators/check_repository.py` | 1 | stderr | `FAIL:`, then one line per error in check order: `docs/routing.example.json: rule 'build' resolve: reference to unknown resolution 'nope'` and `broken link: docs/x.md: missing.md` |
| R4 aborted, the same copy without `docs/routing.example.json` | `python3 -B validators/check_repository.py` | 1 | stderr | one line `FAIL: [Errno 2] No such file or directory: '<copy>/docs/routing.example.json'`; errors collected before the abort are not printed |

`check_project.py` prints text. Its consumer fixture is a temporary project
with a `.radiant.json` whose `frame` and `active_contract` are files,
`contracts` a directory and the other fields `null`.

| Case | Command | Exit | Stream | Bytes |
| --- | --- | --- | --- | --- |
| P1 pass | `python3 validators/check_project.py <tmp>/consumer`, pinned to the entry commit | 0 | stdout | `PASS: Radiant 5c63d28878a0bf9869258946377a79a3c3820c61; pin and paths checked. Task authorization is separate.` |
| P2 pin differs | the same, pinned to forty zeros | 1 | stderr | `HOLD: checkout revision differs from the pin; do not update the pin automatically` |
| P3 no map | `python3 validators/check_project.py <tmp>` | 1 | stderr | `HOLD: [Errno 2] No such file or directory: '<tmp>/.radiant.json'` |
| P4 `--json` | `python3 validators/check_project.py <tmp>/consumer --json` | 2 | stderr | `usage: check_project.py [-h] project` and `check_project.py: error: unrecognized arguments: --json` |
| P5 no argument | `python3 validators/check_project.py` | 2 | stderr | usage, then `check_project.py: error: the following arguments are required: project` |

A selected stack pack appends ` Stack pack: <id>.` to the P1 line, as the
validators README states and `tests/test_integration.py` asserts.

`check_dispatch.py` already prints JSON: success prints the parsed value,
invalid content prints `{"errors": [...]}` on stdout, and both use
`json.dumps(..., ensure_ascii=False)`.

| Case | Command | Exit | Stream | Bytes |
| --- | --- | --- | --- | --- |
| D1 units | `python3 validators/check_dispatch.py units docs/plans/TC-0005-single-source-harness-facts.md` | 0 | stdout | `{"units": [...]}`, 2049 bytes, SHA-256 `616c8c5c59ef5a0a2da7f6696ad215b7e535ddc056ef73488ac1acf3b924da80` |
| D2 units from stdin | `python3 validators/check_dispatch.py units - < templates/task-contract.md` | 0 | stdout | SHA-256 `9439817cb7f9de70a8e442204e6f40397c1f7941c265cf804e24b67b625fd42a` |
| D3 no block | `python3 validators/check_dispatch.py units README.md` | 1 | stdout | `{"errors": ["contract without a radiant-units block"]}` |
| D4 schema 2 routing | `python3 validators/check_dispatch.py routing docs/routing.example.json` | 0 | stdout | the folded view `{"schema": 2, "rules": [...], "default": [...]}`, 1165 bytes, SHA-256 `3dc25c4e27c48fa7ce7b1021f0333f7ab69e41bf2279560ead5e28dbc6cdf196` |
| D5 schema 1 routing | `python3 validators/check_dispatch.py routing tests/fixtures/routing-schema1.json` | 0 | stdout | 1374 bytes, SHA-256 `31f4f2dcc54290e2a8d0feafdeadf51b9fd47da1d6b476f3cabffad015997cb9` |
| D6 harness without an adapter | `routing` on a schema 1 file whose rule `docs-only` uses `agy` then `codex` | 1 | stdout | `{"errors": ["rule 'docs-only': harness without an adapter 'agy'"]}` |
| D7 missing file | `routing <tmp>/nope.json` | 1 | stdout | `{"errors": ["[Errno 2] No such file or directory: '<tmp>/nope.json'"]}` |
| D8 invalid JSON | `printf '{' \| python3 validators/check_dispatch.py routing -` | 1 | stdout | `{"errors": ["Expecting property name enclosed in double quotes: line 1 column 2 (char 1)"]}` |
| D9 `--json` | `python3 validators/check_dispatch.py --json routing docs/routing.example.json` | 2 | stderr | `usage: check_dispatch.py [-h] {units,routing} ...` and `check_dispatch.py: error: unrecognized arguments: --json` |
| D10 no command | `python3 validators/check_dispatch.py` | 2 | stderr | usage, then `check_dispatch.py: error: the following arguments are required: command` |

`check_contract.py` follows the same protocol as `check_dispatch.py`: success
prints `{"template_version": ..., "practices": [...]}`, invalid content
`{"errors": [...]}` on stdout with exit 1, usage exit 2.

What TC-0005 already gives, and this contract keeps: `validators/dispatch_formats.py`
holds the units, adapter and routing rules and returns plain error strings;
`check_dispatch.py routing` prints the folded schema 1 shape for schema 2;
the phrase `harness without an adapter` is kept on purpose for Demerzel.

### Consumers of the current output

Line references are to Demerzel `67215da9f0b0c5b1beca1451f161872ff7d62645`.

| Reader | What it relies on |
| --- | --- |
| `src/radiant/validators.ts:60,64-78` (`checkProject`) | exit 0 and a stdout line matching `^PASS: Radiant ([0-9a-f]{40}\|[0-9a-f]{64});`, whose commit becomes the pin; exit 1 and a stderr line starting with `HOLD:`, quoted in the message |
| `src/radiant/validators.ts:96-99,108-142` (`errorsOf`, `readUnits`, `checkUnits`) | `units -` on stdin; exit 0 and `{"units": [...]}` with `id`, `role`, `writes` and optional `capability`, `requires`, `depends_on`; exit 1 and `{"errors": [strings]}` on stdout |
| `src/radiant/validators.ts:28,144-194` (`NO_ADAPTER`, `readCandidates`, `readRules`, `checkRouting`) | `routing` with no argument; exit 0 and `{rules: [{id, use, approval?}], default}`; exit 1 and `{"errors": [...]}`, where an error containing `harness without an adapter` becomes `harness-without-adapter` |
| `src/radiant/validators.ts:43-48` (`describe`) | any other exit, including 2, is `validator-failed`; only the first line is quoted |
| `src/core/commands/collect.ts:32`, `src/core/project.ts:16-17` | the report digest: lowercase hex SHA-256 of the report text |
| `.github/workflows/check.yml` | `python3 validators/check_repository.py`, with no argument, on `python:3.9` |

AIKM reaches Radiant through the pin and `check_project.py`; planning did
not inspect AIKM. Keeping the default output byte for byte keeps it working.

## 4. Allowed scope

The paths below assume the recommended option of every question in section
18. Paths that depend on one answer say so; the activation removes them when
the owner chooses otherwise.

### Paths allowed to change

```text
validators/validator_output.py
validators/record_formats.py
validators/check_repository.py
validators/check_project.py
validators/check_dispatch.py
validators/check_contract.py
validators/dispatch_formats.py
validators/README.md
tests/test_validator_output.py
tests/test_record_formats.py
tests/test_repository.py
tests/test_integration.py
tests/test_check_dispatch.py
tests/test_check_contract.py
docs/output-formats.md
docs/verdict.example.json
docs/report.example.md
docs/integration.md
docs/verification.md
docs/capabilities.md
skills/radiant-delegation/SKILL.md
docs/adrs/ADR-0005-structured-validator-output.md
docs/plans/TC-0006-structured-validator-output.md
```

`validators/validator_output.py`, `validators/record_formats.py`, both new
test modules, `docs/output-formats.md`, both examples and the ADR are new.
Conditional paths: `validators/check_contract.py` and
`tests/test_check_contract.py` follow question 8; `validators/record_formats.py`
keeps its library either way, and the `verdict` and `report` commands in
`check_dispatch.py` follow question 5; `skills/radiant-delegation/SKILL.md`
follows question 6; the ADR follows question 7.

`validators/dispatch_formats.py` changes only to name the existing
`harness without an adapter` text as a constant that its messages and the
finding id of section 5 share; no message text changes. In
`tests/test_integration.py` and `tests/test_repository.py`, existing tests
change only where they need the new exact-output assertions.
`docs/integration.md`, `docs/verification.md` and `docs/capabilities.md`
take pointer sentences or one index row only.

The ADR number is the next free one on `main`. At planning, ADR-0004 is the
latest and TC-0007 may also add an ADR; if `ADR-0005` is taken when the Build
starts, the activation renames this path and the unit `writes` to the next
free number, as a non-material amendment.

### Paths read-only

```text
validators/radiant_yaml.py
validators/task_contracts.py
validators/practice_cards.py
validators/adapter_facts.py
validators/routing_resolution.py
adapters/
constitution/
templates/
engineering/
skills/radiant-cycle/
skills/radiant-maintenance/
skills/radiant-delegation/agents.json
skills/radiant-delegation/requirements.json
docs/routing.md
docs/routing.example.json
docs/adrs/ADR-0001-delegation-roles.md
docs/adrs/ADR-0002-backend-dispatch-demerzel.md
docs/adrs/ADR-0003-demerzel-independent-core.md
docs/adrs/ADR-0004-routing-policy-and-resolution.md
docs/history/
docs/plans/ (every file except this contract)
tests/fixtures/
.github/
README.md
AGENTS.md
the Demerzel checkout of section 3
```

### External systems allowed

- None for the Build. GitHub, through `gh`, only for the orchestrator to open
  this contract's PR after the owner authorizes it.

### Network

`DENIED` except the authorized push and PR.

### Execution units

```yaml radiant-units
units:
  - id: TC-0006.1
    role: radiant-dev
    requires: []
    objective: Add the validator result format and the json option to the validators, with the default output unchanged byte for byte.
    writes: [validators/validator_output.py, validators/check_repository.py, validators/check_project.py, validators/check_dispatch.py, validators/check_contract.py, validators/dispatch_formats.py, tests/test_validator_output.py, tests/test_repository.py, tests/test_integration.py, tests/test_check_dispatch.py, tests/test_check_contract.py]
    depends_on: []
    done_when: The suite passes, every json output validates as a validator result, and the cross-revision byte comparison of section 11 shows no difference.
  - id: TC-0006.2
    role: radiant-dev
    requires: []
    objective: Add the verdict and unit report formats, their validation commands and their checked examples.
    writes: [validators/record_formats.py, validators/check_dispatch.py, validators/check_repository.py, docs/verdict.example.json, docs/report.example.md, tests/test_record_formats.py, tests/test_check_dispatch.py, tests/test_repository.py]
    depends_on: [TC-0006.1]
    done_when: The suite passes, both examples validate, and every refusal of section 7 for verdicts and reports has a test.
  - id: TC-0006.3
    role: radiant-dev
    requires: []
    objective: Document the three formats, the compatibility rules and the note for Demerzel.
    writes: [docs/output-formats.md, validators/README.md, docs/integration.md, docs/verification.md, docs/capabilities.md, skills/radiant-delegation/SKILL.md, docs/adrs/ADR-0005-structured-validator-output.md, docs/plans/TC-0006-structured-validator-output.md]
    depends_on: [TC-0006.2]
    done_when: The repository check passes and every field, value and finding id of section 5 appears in docs/output-formats.md.
```

The units run in order; each depends on the one before, so their shared
paths do not overlap in time.

## 5. Required outputs

1. `validators/validator_output.py`: the finding and validator result
   shapes, the one place that renders a result as JSON, and
   `validate_result`, which checks a result against the format below.
2. `--json` on `check_repository.py`, `check_project.py`,
   `check_dispatch.py` and, under question 8, `check_contract.py`, each
   printing the validator result; the default output of each is rendered
   from the same findings and stays byte for byte the entry commit's.
3. `validators/record_formats.py`: `validate_verdict`, `extract_report_block`
   and `validate_report`, with tests in `tests/test_record_formats.py`.
4. Under question 5, `check_dispatch.py verdict <file|->` and
   `check_dispatch.py report <file|->`, with the protocol of `units` and
   `routing`.
5. `docs/verdict.example.json` and `docs/report.example.md`, validated by
   `check_repository.py` as it validates `docs/routing.example.json`.
6. Docs: `docs/output-formats.md` (the three formats, their field tables,
   the finding id catalog, the compatibility and versioning rules), the
   validators README, the note for Demerzel in `docs/integration.md`, one
   pointer in `docs/verification.md`, one row in `docs/capabilities.md`, the
   delegation skill pointers of question 6 and the ADR of question 7.

Do not create additional artifacts without an observed need.

### Data shape: validator result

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
      "location": { "path": "routing.json", "line": null },
      "message": "rule 'docs-only': harness without an adapter 'agy'"
    }
  ],
  "data": null
}
```

| Field | Rule |
| --- | --- |
| `format` | Always `"validator-result"` |
| `schema` | `1`; section "Compatibility and versioning" says when it changes |
| `validator` | The script name: `check_repository.py`, `check_project.py`, `check_dispatch.py` or `check_contract.py` |
| `command` | The `check_dispatch.py` subcommand (`units`, `routing`, and under question 5 `verdict`, `report`); `null` for the other validators |
| `status` | `PASS` when no finding has severity `error`; otherwise the word the default output already uses: `HOLD` for `check_project.py`, `FAIL` for the others |
| `findings` | List in the order the default output lists the same messages; empty on `PASS` today |
| `findings[].id` | One id from the catalog below; it names the kind of finding, so several findings may share it |
| `findings[].severity` | `error` or `warning`; every finding the validators produce today is `error`, and only `error` makes `status` other than `PASS` |
| `findings[].location` | `null`, or `{path, line}`: `path` is the repository-relative POSIX path for a file of the checked tree, the path as given on the command line for an input (`-` for standard input), or a field of `.radiant.json` resolved relative to the project; `line` is an integer from 1, or `null` when the code does not hold the number as a value |
| `findings[].message` | Exactly the text the default output prints for that finding, without the `FAIL:` or `HOLD:` prefix |
| `data` | On `PASS`, the value the default mode reports: `{"documents": n, "links": n}` for `check_repository.py`; `{"revision": "<commit>", "stack_pack": "<id>" or null}` for `check_project.py`; the value `check_dispatch.py` and `check_contract.py` print today. `null` otherwise |

Keys are printed in the order of the table, with
`json.dumps(..., ensure_ascii=False)` and one trailing newline, so the JSON
output is reproducible too.

With `--json`, the result goes to stdout and nothing to stderr, for every
status; exit codes are the default mode's: 0 for `PASS`, 1 for `HOLD` and
`FAIL`, 2 for a usage error. A usage error keeps argparse's text on stderr
in both modes, because no validator result can describe a command that was
not understood; Demerzel treats exit 2 as `validator-failed` either way.

`check_dispatch.py` accepts `--json` both before and after the subcommand
(`check_dispatch.py --json routing` and `check_dispatch.py routing --json`);
`check_project.py` and `check_contract.py` accept it in any position, as
argparse options do.

### Finding id catalog

Under question 2, option (A): one id per check family, plus one id for the
one rule a consumer already tells apart. Every finding gets exactly one id.

| Validator | Id | Findings it covers today |
| --- | --- | --- |
| `check_repository.py` | `repository.delegation` | `check_delegation`: profiles, capabilities, roles and the global block's adapter pointers |
| | `repository.dispatch` | `check_dispatch`: adapter declarations, the routing example and the template's units example |
| | `repository.practices` | `check_practices`: cards, index, card form and the template's practice ids |
| | `repository.contracts` | `check_contracts`: Radiant's own Task Contracts |
| | `repository.portability` | `personal path in portable source` |
| | `repository.links` | `link outside the repository`, `broken link`, `missing anchor` |
| | `repository.constitution` | `the Constitution must have a single normative body` |
| | `repository.records` | the verdict and report examples (output 5) |
| | `repository.aborted` | an error that stops the check, today's single `FAIL: <error>` line |
| `check_project.py` | `project.checkout` | an incomplete Radiant checkout, a root that is not the Git root, a failed `git` call |
| | `project.map` | `.radiant.json` that escapes, cannot be read, is not JSON, repeats a field or has other fields than the template |
| | `project.pin` | `radiant_revision` that is not a full commit, or differs from the checkout |
| | `project.clean` | local changes in the Radiant checkout |
| | `project.path` | a map field whose path escapes, is missing or has the wrong type |
| | `project.profile` | the Engineering Profile and its stack pack line |
| `check_dispatch.py` | `dispatch.input` | an input that cannot be read or is not JSON |
| | `dispatch.units` | the `radiant-units` block: missing, repeated, its YAML and its units |
| | `dispatch.routing` | routing content, except the next row |
| | `dispatch.routing.harness-without-adapter` | every routing error containing `harness without an adapter` |
| | `dispatch.verdict` | a verdict document (question 5) |
| | `dispatch.report` | a unit report block (question 5) |
| `check_contract.py` | `contract.input` | a contract, Profile or Radiant file that cannot be read |
| | `contract.content` | every rule of `task_contracts.py` |

The `harness without an adapter` id is chosen where the message is built,
through the constant of section 4, not by searching the finished text.

### Default output rendered from the findings

Each validator builds its findings first and renders both modes from them:

- `check_repository.py`: `PASS: {documents} documents; {links} local links.`
  on stdout; `FAIL:` and one message per line on stderr; for
  `repository.aborted`, the single line `FAIL: {message}` on stderr.
- `check_project.py`: the `PASS:` line of section 3 on stdout; for the first
  finding, `HOLD: {message}` on stderr, exit 1. The check stops at its first
  divergence today and keeps doing so, so a `HOLD` result has one finding.
- `check_dispatch.py` and `check_contract.py`: the parsed value, or
  `{"errors": [messages]}` on stdout.

A test asserts, for each validator and status, that the default output
equals what this rendering gives for the result `--json` prints.

`check_repository.py` gains an argument parser that accepts only `--json`.
Any other argument, which the entry commit ignores, exits 2. The README
documents the command without arguments and CI calls it that way.

### Data shape: verdict

```json
{
  "format": "verdict",
  "schema": 1,
  "verdict": "FAIL",
  "by": "radiant-verifier",
  "subject": {
    "contract": "TC-0025",
    "unit": "TC-0025.1",
    "revision": "5c63d28878a0bf9869258946377a79a3c3820c61",
    "report_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  },
  "reasons": [
    {
      "id": "F1",
      "severity": "error",
      "location": { "path": "src/sync/verify.py", "line": 42 },
      "message": "sync accepts content whose digest does not match",
      "fix_target": "Task Contract"
    }
  ]
}
```

| Field | Rule |
| --- | --- |
| `format`, `schema` | `"verdict"`, `1` |
| `verdict` | `PASS`, `HOLD` or `FAIL`. `PASS`: no reason has severity `error`. `HOLD`: judging needs a decision the author of the verdict does not hold, as the Constitution's `HOLD`; at least one `error` reason says which. `FAIL`: nonconformance found; at least one `error` reason |
| `by` | `orchestrator`, `human`, or a profile name from `agents.json`, such as `radiant-verifier` |
| `subject.contract` | `TC-` and four digits |
| `subject.unit` | `null` for the whole contract, or an id of that contract's form `TC-0000.N` |
| `subject.revision` | The full commit judged: 40 or 64 lowercase hex characters |
| `subject.report_sha256` | `null`, or the 64 lowercase hex SHA-256 of the report judged, as Demerzel's `collect` computes it |
| `reasons` | List of findings with the validator result's `id`, `severity`, `location` and `message`, plus optional `fix_target` |
| `reasons[].id` | A token matching `[A-Za-z0-9][A-Za-z0-9._-]*`: a reviewer's own label such as `F1`, or a validator finding id when the reason comes from a validator |
| `reasons[].fix_target` | Optional: one of the Constitution's `fixTarget` layers, written as the Constitution names them (`Frame`, `Challenge`, `Spec`, `Design`, `Plan`, `Task Contract`, `Procedure`, `Verification Rule`, `Knowledge`, `Context`, `Operational Memory`) |

A verdict holds no model ID and no time. The model goes to the provenance
line of the report, as the delegation skill requires. The time is the
recording's, which Demerzel #36's `at` already holds.

Under question 3, option (A), the three values are closed: a critique that
needs fixes before acceptance, which TC-0005 recorded as "PASS WITH FIXES",
is `FAIL` with `error` reasons, each with its `fix_target`, and the next
round confirms each fix before a `PASS`; nits are `warning` reasons of a
`PASS`. A verdict's `PASS`, `HOLD`, `FAIL` judge someone else's work; the
report's `DONE`, `HOLD`, `FAIL` below state the author's own.

### Data shape: unit report

Under question 4, option (A): one fenced `radiant-report` block, in the
restricted YAML of [execution units](../../contracts/README.md#execution-units),
at the top of the Completion report at `.radiant/reports/<id>.md`. The rest
of the report stays section 16 of the template, so the digest Demerzel
computes covers both.

```yaml radiant-report
contract: TC-0025
unit: TC-0025.1
status: DONE
revision: "5c63d28878a0bf9869258946377a79a3c3820c61"
changed: [src/sources/fetch.py, tests/sources/test_fetch.py]
checks:
  - command: "bun run check"
    exit: 0
reasons: []
```

| Field | Rule |
| --- | --- |
| block | Exactly one `radiant-report` block in the file, read by `radiant_yaml.py` |
| keys | Exactly `contract`, `unit`, `status`, `revision`, `changed`, `checks` and `reasons` |
| `contract`, `unit` | As the verdict's subject; `unit` is required here and starts with `contract` |
| `status` | `DONE`, `HOLD` or `FAIL`, the Constitution's states, equal to the report's `Status` |
| `revision` | The full commit the unit ended at, always quoted, since it may start with a digit |
| `changed` | Paths the unit changed, relative and normalized by the rule `writes` follows; may be empty |
| `checks` | List of `{command, exit}`: a non-empty command and its integer exit code; may be empty |
| `reasons` | List of non-empty texts; at least one for `HOLD` and `FAIL` |

Comparing `changed` with the unit's `writes` stays the orchestrator's
readback, as the delegation skill says; the format does not read the
contract.

### Validation commands for verdicts and reports

Under question 5, option (A), with the protocol of `units`:

- `check_dispatch.py verdict <file|->` prints the parsed verdict and exits 0,
  or `{"errors": [...]}` and exit 1.
- `check_dispatch.py report <file|->` prints the parsed block as JSON and
  exits 0, or `{"errors": [...]}` and exit 1.
- With `--json`, both print the validator result, with ids
  `dispatch.verdict` and `dispatch.report`.

Errors name the field and, for reasons, their position, as the routing
errors do. Verdicts and reports are validated strictly: an unknown key is
refused, as in routing files, because their writers are agents at the same
pin.

### Compatibility and versioning

- **Default output.** Without `--json`, every validator prints the same
  bytes, on the same streams, with the same exit code as at the entry
  commit, for every input. Section 11 proves it by comparing the entry
  commit's validators with the Build's on the same trees and inputs.
- **Usage text** (exit 2, stderr) is outside that rule: it lists `--json` and
  the new subcommands. The exit code stays 2.
- **Demerzel at its current pin** (`93d61c0e1f39025e55cc10049cc82c9854c04434`)
  sees nothing until it bumps the pin ([no silent update](../integration.md#no-silent-update)).
  After a bump, its readers of section 3 keep working, because the default
  output does not change and Demerzel never passes `--json`.
- **Readers of the JSON formats** ignore keys they do not know. Adding an
  optional key or a finding id keeps `schema` at 1; removing or renaming a
  key, changing a value's meaning, or adding a `status`, `severity` or
  `verdict` value makes it 2. Radiant's own validation of verdicts and
  reports stays strict, as above.
- **Formats are stdlib-checked.** No JSON Schema file and no new dependency:
  the field tables in `docs/output-formats.md` and the Python validators are
  the definition, as `docs/routing.md` and `dispatch_formats.py` are for
  routing.

### Note for Demerzel

The follow-up belongs to faelplg/demerzel#36 and a Demerzel session; this
Build changes no Demerzel file. The note, which `docs/integration.md` adds
under the Demerzel boundary, says what Radiant now offers:

- `check_project.py --json` gives `data.revision`, so `checkProject` can read
  the pin without the `PASS` regular expression;
- `check_dispatch.py --json` gives `dispatch.routing.harness-without-adapter`,
  so `checkRouting` can stop matching the `NO_ADAPTER` phrase;
- `demerzel record` stores a verdict that `check_dispatch.py verdict -`
  accepts, with the values `PASS`, `HOLD` and `FAIL` instead of the
  `accepted|rejected` its issue body proposes, and checks
  `subject.report_sha256` against the collected digest;
- `collect` can read the report's status with `check_dispatch.py report -`.

### Standing decisions

These are the author's proposals where issue #36, a non-goal or the baseline
already settles the choice. They are not owner decisions and do not go into
section 18; each stands unless the owner overturns it in review.

| Decision | Choice | Basis |
| --- | --- | --- |
| How the default output stays unchanged | Both modes render from one findings list; messages are today's exact strings | Issue #36 acceptance; section 3 baseline |
| `status` values | The word each validator already prints: `HOLD` for `check_project.py`, `FAIL` for the others | `check_project.py:121`, `check_repository.py:183,193`; Demerzel's `pin-mismatch` reads `HOLD:` |
| `severity` | `error` and `warning`; validators emit only `error` today | Issue #36 asks for severity; a verdict needs non-blocking reasons, the nits of TC-0005's provenance |
| Usage errors | Argparse text on stderr, exit 2, in both modes | `check_dispatch.py` and `check_contract.py` today; Demerzel's `describe` |
| JSON Schema files | None; field tables plus stdlib validators | EB-06; the routing precedent |
| Verdict without model or time | Model in provenance, time in the recording | radiant-delegation provenance; Demerzel #36's `at` |
| Report and contract | The format does not compare `changed` with `writes` | Delegation skill readback |
| Demerzel compatibility tests | Tests mirror the readers of section 3 | TC-0005 section 11 |

### Build order

Each step is one commit; after each, every automated check of section 11
passes. New files are staged before the full test run:
`tests/test_repository.py` copies only `git ls-files` into its fixtures.

1. **Exact output first.** Before any validator changes, add exact-output
   tests for the baseline cases of section 3 that no test asserts yet, and
   see them pass on the entry code. They are the regression net of step 2.
2. **Validator result, test-first (TC-0006.1).** Tests for the format,
   `validate_result`, `--json` on each validator and both renderings; see
   them fail; implement; see them pass. Commit:
   `feat(validators): add structured json output`.
3. **Verdict and report, test-first (TC-0006.2).** Tests for each rule of
   section 7, both examples and both commands; see them fail; implement.
   Commit: `feat(validators): add verdict and unit report formats`.
4. **Docs (TC-0006.3).** Commit:
   `docs(validators): document validator output, verdict and report formats`.

## 6. Non-goals

This task must **not**:

- change any Demerzel, AIKM or other consumer file, or Demerzel's pin;
- change the text of any message in `dispatch_formats.py`,
  `task_contracts.py`, `practice_cards.py` or `radiant_yaml.py`, or the
  units and routing formats;
- change the template, its version or its section 16, or any adapter file;
- make any gate require a verdict or a report block; adoption is the
  orchestrator's and Demerzel's;
- add a JSON output to `adapters/render_bootstrap.py`;
- add options other than `--json`, such as quiet or color modes;
- record verdicts, compute digests or store anything; Radiant only defines
  and validates;
- update the living pages in `faelplg/design-systems`; `AGENTS.md` asks for
  that after a skill or ADR change, so the orchestrator tracks it as a
  follow-up issue.

Finding an improvement outside this scope does not authorize implementing it.

Record it as an observation or a Learn Back candidate.

# 7. Functional requirements

- [ ] Without `--json`, each case of section 3 gives the same exit code and the same bytes on stdout and stderr as at the entry commit, by the cross-revision comparison of section 11; usage text is the only exception.
- [ ] `--json` on `check_repository.py`, `check_project.py`, `check_dispatch.py units` and `check_dispatch.py routing`, and under question 8 `check_contract.py`, prints one validator result on stdout, nothing on stderr, and exits 0 for `PASS` and 1 otherwise.
- [ ] Every result printed in the tests validates with `validate_result`; `validate_result` refuses a missing or unknown top-level key, a `status` that contradicts the severities, an unknown severity, an id outside the catalog, a `location` that is neither `null` nor `{path, line}`, a `line` below 1 and a non-null `data` on a status other than `PASS`.
- [ ] For each validator and status, the default output equals the rendering of the findings that `--json` prints for the same input.
- [ ] Every finding of the validators has one id from the catalog of section 5; a routing error naming a harness without an adapter, from either schema, has `dispatch.routing.harness-without-adapter`, and other routing errors `dispatch.routing`.
- [ ] `check_project.py --json` gives `HOLD` with one `project.pin` finding for case P2 and `PASS` with `data.revision` equal to the pin for case P1, and `data.stack_pack` names a selected pack.
- [ ] `check_repository.py` with an argument other than `--json` exits 2; with no argument its output is unchanged.
- [ ] `check_dispatch.py` accepts `--json` before and after the subcommand, with the same result.
- [ ] `validate_verdict` refuses: an unknown or missing key at any level; a `verdict` outside the three; a `PASS` with an `error` reason; a `HOLD` or `FAIL` without one; a `by` that is neither `orchestrator`, `human` nor a profile; a malformed contract, unit or revision; a unit of another contract; a `report_sha256` that is not 64 lowercase hex; a reason id outside its pattern; a `fix_target` outside the Constitution's layers.
- [ ] `validate_report` refuses: no block or more than one; invalid restricted YAML, with the line; an unknown or missing key; a `status` outside `DONE`, `HOLD`, `FAIL`; a `HOLD` or `FAIL` without reasons; a unit of another contract; a revision that is not a full commit; a path in `changed` that is absolute or not normalized; a check without command or with a non-integer exit.
- [ ] Under question 5, `check_dispatch.py verdict` and `report` follow the `units` protocol, from a path or `-`, and `docs/verdict.example.json` and `docs/report.example.md` pass them and `check_repository.py`.
- [ ] `check_repository.py` refuses a verdict or report example that its validator refuses, with `repository.records` in JSON mode.

# 8. Engineering Check

| Baseline                          | Status           | Application in this task | Evidence          |
| --------------------------------- | ---------------- | ------------------------ | ----------------- |
| EB-01 Deliberate complexity       | `REQUIRED`       | One result shape for every validator, one renderer, two record formats; family ids rather than one id per message; no schema files | Diff review against section 5 |
| EB-02 Correctness and contracts   | `REQUIRED`       | Default output byte for byte; JSON output always valid against its own validator; Demerzel's readers keep their inputs | Cross-revision `cmp`; `validate_result` over every test output |
| EB-03 Verification and tests      | `REQUIRED`       | Exact-output net before the change, test-first, mutation proof of each rule | Commands in section 11 |
| EB-04 Security and privacy        | `REQUIRED`       | Validators stay read-only; `changed` refuses absolute and `..` paths; a verdict carries no model ID or secret | Tests; readback |
| EB-05 Maintainability             | `REQUIRED`       | Each message lives in one place and both modes render it; the id catalog lives in one table in code and one in docs | `rg` for duplicated message literals; review |
| EB-06 Dependencies                | `REQUIRED`       | Standard library only | Diff review |
| EB-07 Diagnosis                   | `REQUIRED`       | Every finding has id, location when known and today's message; record errors name the field | Assertions on ids and message text |
| EB-08 Experience and efficiency   | `APPLICABLE`     | A consumer writes a reader from `docs/output-formats.md` alone | Readback of the doc against the example outputs |

### Practices

| Practice | Serves | Why it applies here | Evidence |
| --- | --- | --- | --- |
| `tdd` | EB-03 | Every expected output is known before coding | Failing runs before each implementation, in the Completion report |
| `test-strategy` | EB-03 | Format rules are unit tested; each command is proven at its CLI boundary on real inputs | `tests/test_validator_output.py`, `tests/test_record_formats.py`, command and repository tests |
| `semantic-versioning` | EB-02 | Three published formats whose consumers pin Radiant | The `schema` rule of section 5 and its doc |
| `adr` | EB-01 | A consumer-facing output protocol, costly to change once read | The ADR, under question 7 |

# 9. Project-specific constraints

Taken from `AGENTS.md` and the earlier contracts:

- Python 3.9+, standard library only; no `match`, no `X | Y` types; CI runs
  `python:3.9`.
- English, plain hyphen, no em or en dash, no horizontal dividers in new text.
- Validators stay read-only.
- No absolute personal path in any Markdown file; the repository check
  refuses them. Examples use fictional ids such as `TC-0025`, as the
  template does.
- Model IDs only in the adapters and in reports.

# 10. Dependency policy

### New runtime dependency allowed?

`NO`

# 11. Verification plan

## Automated

```text
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py --json
python3 -m unittest discover -s tests -v
python3 validators/check_contract.py docs/plans/TC-0006-structured-validator-output.md
python3 validators/check_dispatch.py units docs/plans/TC-0006-structured-validator-output.md
python3 validators/check_dispatch.py routing docs/routing.example.json
python3 validators/check_dispatch.py --json routing docs/routing.example.json
python3 validators/check_dispatch.py verdict docs/verdict.example.json
python3 validators/check_dispatch.py report docs/report.example.md
git diff --check
git diff --cached --check
```

## Cross-revision byte comparison

The default output is compared by running the entry commit's validators and
the Build's on the same trees and inputs, at the end of each unit and once
more at the end:

```sh
ENTRY=5c63d28878a0bf9869258946377a79a3c3820c61
W=$(mktemp -d)
mkdir "$W/new" "$W/old"
git archive HEAD | tar -x -C "$W/new"
git archive HEAD | tar -x -C "$W/old"
rm -r "$W/old/validators"
git archive "$ENTRY" validators | tar -x -C "$W/old"
```

In each of the two trees, from its root, run every case below and save exit
code, stdout and stderr; then compare each pair with `cmp`, all exiting 0.

- R1 and R3 of section 3 with `python3 -B validators/check_repository.py`,
  and R4 with the routing example removed. R3's faults are applied
  identically to both trees.
- D1 to D8 of section 3 with relative paths, so messages naming a path are
  equal in both trees, plus `routing` with no argument and
  `XDG_CONFIG_HOME` pointing to a directory holding a copy of
  `tests/fixtures/routing-schema1.json` as `radiant/routing.json`, and
  `units -` on standard input for every `docs/plans/TC-*.md`.
- Under question 8, `check_contract.py` on every `docs/plans/TC-*.md`, on
  `templates/task-contract.md` and on a contract without section 8.
- For `check_project.py`, each tree becomes a Git repository
  (`git init -q`, `git add -A`, `git commit -q` with fixed author and date
  variables), and the fixture consumer of section 3 is pinned to that
  tree's own commit for P1, to forty zeros for P2, has no map for P3, and
  has a dirty checkout for one more case. P1's stdout is compared after
  replacing the 40-hex commit with `<rev>`; the others are compared raw.

If the entry commit's validators refuse a tree for a reason other than the
faults applied, the Build stops on HOLD and reports it.

## Focused verification

- Every item of section 7 has a test. Format tests run on data; command and
  repository tests run the real command, as `tests/test_check_dispatch.py`,
  `tests/test_repository.py` and `tests/test_integration.py` do.
- Exact-output tests assert the baseline strings of section 3 for R1's
  pattern, R3, R4, P1, P2, D3, D6 and D8, so the property outlives this
  contract's comparison.
- Failing-before: each new test is run before its implementation and seen to
  fail, and the Completion report shows each run. Tests of new modules fail
  with `ModuleNotFoundError`, which proves only that they reach the new
  code; each rule's own proof is its mutation below.
- Mutation proof, after each commit and one change at a time: render the
  default `PASS` line from a changed template; print the result on stderr in
  JSON mode; return `PASS` with an `error` finding; return `FAIL` instead of
  `HOLD` for `check_project.py`; drop `location`; give every routing error
  `dispatch.routing`; print the result without `--json`; ignore `--json`
  after the subcommand; accept a `PASS` verdict with an `error` reason; accept
  a `HOLD` verdict without reasons; accept a report status outside the
  three; accept two report blocks; accept a short revision; accept an
  unknown verdict key. Commit before mutating; see the named test fail;
  restore with `git checkout -- <file>`; see the suite pass; gate each step
  on the exit code. The report names the test each mutation broke.
- Demerzel compatibility, in `tests/test_integration.py` and
  `tests/test_check_dispatch.py`: without `--json`, `check_project.py`
  matches `^PASS: Radiant ([0-9a-f]{40}|[0-9a-f]{64});` on stdout, or exits 1
  with a stderr line starting `HOLD:`; `units -` and `routing` keep the
  shapes of section 3; an adapterless harness keeps the phrase
  `harness without an adapter`. Under question 9, the Build confirms these
  against the recorded Demerzel commit and reports the probe in section 16.
- `rg` over `validators/` finds each message literal of the changed
  validators once, so the two modes cannot drift apart.

## Readback

After execution:

- reopen each changed file, both examples, the field tables and the id
  catalog in `docs/output-formats.md`, and the JSON output of each validator
  for one `PASS` and one non-`PASS` case;
- confirm that no path outside the Allowed scope changed, against the entry
  commit, including committed, staged, unstaged and untracked changes
  (`git diff --name-only <entry>..HEAD` and `git status --porcelain`).

## Independent critique

`REQUIRED`

- `radiant-verifier` at `deep`, independent of the author as
  [Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence)
  requires: neither the Build session nor the session that wrote this
  contract. Following the 2026-11-24 owner routing, it runs on a model from a
  vendor different from the Build's; this is a routing choice, not a rule
  this contract adds ([delivery flow](../delivery-flow.md#5-independent-critique)).
  It checks the result against this contract, issue #36's acceptance and
  section 18, reruns the cross-revision comparison itself, and writes one
  reason of its own verdict in the new format as a consumer would.
- Launched and collected by the orchestrator, never by the Build. The
  orchestrator records role, capability, harness, full model ID and command
  in the Completion report's provenance.
- External prerequisites: the chosen harness installed and authenticated on
  the owner's machine.

# 12. Acceptance criteria

The task can only be declared `DONE` when:

- [ ] the cross-revision comparison of section 11 exits 0 for every case, so the default output of every validator is the entry commit's (issue #36);
- [ ] `python3 -m unittest discover -s tests -v` passes, with every format rule of section 7 tested and every printed result validated by `validate_result` (issue #36: "Schemas documented and tested");
- [ ] `docs/output-formats.md` documents the validator result, the finding id catalog, the verdict and the unit report with every field and value of section 5, and the versioning rule;
- [ ] `docs/verdict.example.json` and `docs/report.example.md` pass their validators and `check_repository.py`;
- [ ] the Demerzel compatibility tests of section 11 pass, and the probe of question 9, if chosen, is reported;
- [ ] `docs/integration.md` has the note for Demerzel, linking faelplg/demerzel#36;
- [ ] `git diff --name-only <entry>..HEAD` shows no file outside the Allowed scope and no Demerzel change;
- [ ] all applicable checks in section 11 pass;
- [ ] there was no change outside the Allowed scope;
- [ ] relevant limitations are recorded;
- [ ] the final evidence was read, not just presumed from the exit code.

# 13. HOLD conditions

Stop and ask for a decision when:

- a question of section 18 has no recorded answer at activation, or the Build
  would need to depart from an answer;
- keeping the default output byte for byte would need a change to a message,
  a stream or an exit code, or the entry commit's validators refuse a
  comparison tree for another reason;
- a finding fits no id of the catalog, or one id would need splitting;
- a Demerzel reader of section 3 would need the default output to change;
- `main` gains a change to a path of section 4 after activation, such as
  TC-0007 landing an adapter or an ADR with the same number;
- the agent would need to write outside the authorized paths;
- the minimal solution no longer fits the contract.

`HOLD` is a valid result.

# 14. FAIL conditions

Mark `FAIL` when:

- acceptance criteria cannot be met;
- any default output differs from the entry commit's in the cross-revision
  comparison;
- a JSON output fails its own validator;
- verification shows a material regression in the existing checks;
- an external blocker makes the goal impossible within this contract.

Do not disguise `FAIL` as `DONE WITH NOTES`.

# 15. Change budget

The agent may:

- restructure the four validators so that each check returns findings with
  an id, keeping every message, stream, exit code and check order;
- name the `harness without an adapter` text as a constant in
  `dispatch_formats.py`;
- update directly affected tests and pointers.

The agent may not, without HOLD:

- change a message, the units or routing formats, or a format of another
  module;
- add finding ids, keys, values, commands or options that section 5 and the
  owner's answers do not name;
- refactor validators beyond what the findings need.

# 16. Completion report

When finished, answer briefly in the format below. In
[delegation](../../skills/radiant-delegation/SKILL.md), this report is the
Build's return to the orchestrator.

### Status

`DONE | HOLD | FAIL`

### Changed

- `[path]: [what changed]`, with line references cited alongside the commit

### Verification evidence

```text
[commands and results, including every cross-revision comparison and each
failing-before and mutation run]
```

### Engineering notes

- `[relevant trade-off or N/A]`

### Remaining limitations

- `[known limitation or none]`

### Learn Back candidate

- `[what this task taught that may deserve change elsewhere, or none]`

### Provenance

- `[one line per delegation round: role, capability, harness, full model ID,
  state and usage, as radiant-delegation requires]`

# 17. Completion rule

> **Do not declare DONE because the code looks right. Declare DONE only when the observable criteria, the applicable engineering and the verification evidence converge.**

# 18. Owner decisions

None recorded yet. The owner's answers to the questions below are recorded
here from the owner's own message, with date and contract impact, before the
Build starts. Each question is a plain choice; option (A) is the author's
recommendation, and sections 4, 5, 7 and 11 are written for it.

### Open questions

1. **What `--json` means for `check_dispatch.py`, which already prints JSON.**
   - (A) `--json` prints the validator result; today's success value moves to
     `data` and each error string becomes a finding. The default output stays
     today's JSON, byte for byte. Consequence: the three validators share one
     format and Demerzel can read ids; `check_dispatch.py` has two JSON
     outputs to keep stable.
   - (B) No flag; today's output is documented as its structured form.
     Consequence: one output; its errors keep no id, severity or location,
     so the issue's schema covers two validators, and `harness without an
     adapter` stays a phrase to match.
   - Recommendation: (A), because the issue names `check_dispatch.py` and the
     only finding a consumer tells apart today needs an id.
   - Contract impact: output 2, the `command` field, the
     `check_dispatch.py` rows of the catalog and the `--json` position rule.
2. **How fine finding ids are.**
   - (A) One id per check family, plus `dispatch.routing.harness-without-adapter`,
     as the catalog of section 5. Consequence: library modules keep returning
     plain strings; a consumer that needs a finer split asks for it with
     evidence.
   - (B) One id per rule, for every message of every library module.
     Consequence: the finest reading for consumers; every library module
     changes its return type, and on the order of 150 error sites (counted
     by `errors.append`, `errors +=`, `errors.extend` and `raise ValueError`
     in `validators/`) become public names.
   - Recommendation: (A), the smallest set that serves the one observed
     need (EB-01).
   - Contract impact: the catalog, section 4's limit on
     `dispatch_formats.py`, the change budget.
3. **Verdict values, the "PASS WITH FIXES" case and Demerzel #36's words.**
   - (A) Exactly `PASS`, `HOLD`, `FAIL`. A critique that needs fixes is `FAIL`
     with `error` reasons and `fix_target`; the next round confirms each fix,
     as the delegation skill already says; nits are `warning` reasons of a
     `PASS`. Demerzel #36 stores these values instead of `accepted|rejected`.
     Consequence: the issue's three words; a fixable finding reads as `FAIL`
     until the round that confirms the fix.
   - (B) A fourth value, `PASS_WITH_FIXES`. Consequence: matches the word
     TC-0005 used; readers must decide whether it accepts, and the issue's
     three-value set grows.
   - Recommendation: (A).
   - Contract impact: the `verdict` rule and the paragraph after the verdict
     table, the verdict refusals of section 7 and the note for Demerzel.
4. **Unit report format.**
   - (A) One `radiant-report` block in restricted YAML at the top of the
     Markdown Completion report. Consequence: one file, readable by people
     and by `radiant_yaml.py`; Demerzel's digest covers both.
   - (B) A sibling `.radiant/reports/<id>.json`. Consequence: plain JSON;
     two files to collect, digest and keep consistent.
   - (C) Required Markdown headings only. Consequence: no new syntax; a
     reader parses prose headings, the fragility this issue removes.
   - Recommendation: (A), the same pattern as `radiant-units`.
   - Contract impact: the unit report shape, `validate_report`, the report
     example and the delegation skill pointer.
5. **How verdicts and reports are validated.**
   - (A) `check_dispatch.py verdict <file|->` and `report <file|->`, with the
     `units` protocol. Consequence: Demerzel validates through its pin, as it
     does units and routing, and keeps no format code; two more public
     commands to keep stable.
   - (B) Library functions used by the tests and `check_repository.py` only.
     Consequence: no new command; Demerzel #36 must reimplement the rules or
     store unvalidated documents, against "no format of its own".
   - Recommendation: (A).
   - Contract impact: output 4, the commands of section 5, the `verdict` and
     `report` items of section 7 and the catalog's two ids.
6. **Adoption in the delegation skill.**
   - (A) `skills/radiant-delegation/SKILL.md` points to the formats: the
     verifier's judgment is a verdict in the format, and a backend dispatch
     report starts with the `radiant-report` block; the skill version moves
     from `0.2.2` to `0.2.3`. No gate requires either. Consequence: agents
     produce what Demerzel reads; a consumer that bumps its pin gets the new
     instruction.
   - (B) Formats only in `docs/output-formats.md`. Consequence: no process
     change; verdicts stay prose until a later change adopts them.
   - Recommendation: (A), so the formats have producers when Demerzel #36
     lands.
   - Contract impact: the skill path of section 4 and unit TC-0006.3.
7. **ADR.**
   - (A) A new ADR, numbered as section 4 says, records the validator output
     protocol, the verdict and the report formats and their versioning rule.
     Consequence: the decision lives where `AGENTS.md` says structural
     decisions live.
   - (B) No ADR; `docs/output-formats.md` and this contract record it.
     Consequence: one document fewer.
   - Recommendation: (A).
   - Contract impact: the ADR path, unit TC-0006.3 and the `adr` practice.
8. **`check_contract.py`.**
   - (A) It gains `--json` too, with ids `contract.input` and
     `contract.content`. Consequence: every Radiant validator that prints a
     result shares one format; one more validator to compare byte for byte.
   - (B) Left out, with a follow-up issue. Consequence: the scope stays the
     three validators the issue names; one validator keeps a different
     protocol for now.
   - Recommendation: (A), because it already shares `check_dispatch.py`'s
     protocol and the inconsistency would otherwise need its own issue.
   - Contract impact: its paths in section 4, output 2, the catalog and the
     comparison cases of section 11.
9. **Demerzel compatibility probe.**
   - (A) The Build reads, read-only, `src/radiant/validators.ts`,
     `src/core/commands/collect.ts` and `src/core/project.ts` at the Demerzel
     commit recorded at activation, confirms the line references of section
     3 and reports in section 16. Consequence: the compatibility tests mirror
     the real readers; the sandbox needs read access to that checkout.
   - (B) No probe; the tests mirror the references as planned. Consequence:
     no consumer access; a drift in Demerzel since planning is found at its
     pin bump.
   - Recommendation: (A), as TC-0005 did by its own owner decision 7; that
     answer does not carry over to this contract.
   - Contract impact: the Demerzel input of section 3 and the Demerzel
     compatibility check of section 11.
