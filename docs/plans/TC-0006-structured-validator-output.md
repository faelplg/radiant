# Radiant Task Contract - Radiant - Demerzel synergy / structured validator output

**Contract ID:** `TC-0006`\
**Template version:** `0.4`\
**Project:** `radiant`\
**Iteration:** `Demerzel synergy milestone, issue #36`\
**Status:** `VERIFY` - critique fixes locally verified; independent recheck and owner ratification pending\
**Owner:** `Fael (human); Build by an authorized agent`\
**Risk tier:** `2` - the change reaches `validators/check_project.py` and `validators/check_dispatch.py`, the pin and dispatch gates Demerzel calls through its pin and parses by their exact output, `validators/check_repository.py`, the CI gate of every Radiant change, and it defines the verdict format faelplg/demerzel#36 will store as Radiant defines it\
**Capability:** `default`\
**Engineering Baseline:** `Radiant Engineering Baseline v0.1`\
**Engineering Profile:** `none`\
**Entry commit:** `51304981b39c79830995a6d9c283ebaf54a80b1f`; planning baseline: `5c63d28878a0bf9869258946377a79a3c3820c61`\
**Tracking:** [issue #36](https://github.com/faelplg/radiant/issues/36), sub-issue of epic [#30](https://github.com/faelplg/radiant/issues/30), milestone "Demerzel synergy" (due 2026-12-11); the consumer is [faelplg/demerzel#36](https://github.com/faelplg/demerzel/issues/36), which records verdicts by reading the format defined here; related [#29](https://github.com/faelplg/radiant/issues/29) (the `agy` adapter, planned in parallel as TC-0007) and [faelplg/demerzel#60](https://github.com/faelplg/demerzel/issues/60)

Routing: the Build runs as `radiant-dev` at `standard`, the build tier, on
the Codex harness. The independent critique runs as `radiant-verifier` at
`deep`, on a model from a vendor different from the Build's, as section 11
defines. Model IDs go only in the provenance lines of the Completion report,
as [radiant-delegation](../../skills/radiant-delegation/SKILL.md#provenance)
requires.

Activation: the owner authorized the Build on 2026-12-03 at 15:07 BRT:
"Sim pros builds e issue." ("Yes to the builds and the issue."). The entry
commit is `51304981b39c79830995a6d9c283ebaf54a80b1f`. The read-only Demerzel
probe uses its current `origin/main`,
`67215da9f0b0c5b1beca1451f161872ff7d62645`.

Activation amendment (2026-12-03): TC-0007 owns ADR-0005 by owner decision;
this contract uses ADR-0006 in section 4 and unit TC-0006.3. The section 3
baseline was recaptured at the new entry with Python 3.13.14: R1 and R2 now
print `PASS: 71 documents; 567 local links.` (37 bytes including newline).
D1, D2, D4 and D5 retain their recorded lengths and SHA-256 values. The new
entry adds planning documents only; no adapter code landed. All other cases
are protected by the exact-output tests and the cross-revision comparison.
The Demerzel readers and digest implementation retain the section 3 line
references and protocols, confirmed with `git show` at the recorded commit.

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
  `digest` is the report digest `collect` computes. By the owner's
  2026-11-17 decision recorded on both issues, Demerzel uses the values
  defined here, so `accepted|rejected` gives way to the `PASS`, `HOLD`,
  `FAIL` of #36; question 2 of section 5 asks only whether that set gains a
  fourth value.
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
  `93d61c0e1f39025e55cc10049cc82c9854c04434`. Under question 8 of section
  5, the Build reads Demerzel only with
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
| P6 failed `git` call, run from a `git archive` copy that is not a Git repository | `python3 -B validators/check_project.py <tmp>/consumer` | 1 | stderr | `HOLD: fatal: not a git repository (or any of the parent directories): .git`, from `error.stderr.strip()` of the `CalledProcessError` (`check_project.py:120`), not `str(error)` |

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
| D6 harness without an adapter | `routing` on a schema 1 file whose rule `docs-only` uses the fictional `unknown-harness` then `codex` | 1 | stdout | `{"errors": ["rule 'docs-only': harness without an adapter 'unknown-harness'"]}` |
| D6b phrase in another error | `routing -` with a schema 1 rule whose id is `x harness without an adapter` | 1 | stdout | `{"errors": ["rule 'x harness without an adapter': id is not kebab-case"]}`, an error that contains the phrase and is not about an adapter |
| D7 missing file | `routing <tmp>/nope.json` | 1 | stdout | `{"errors": ["[Errno 2] No such file or directory: '<tmp>/nope.json'"]}` |
| D8 invalid JSON | `printf '{' \| python3 validators/check_dispatch.py routing -` | 1 | stdout | `{"errors": ["Expecting property name enclosed in double quotes: line 1 column 2 (char 1)"]}` |
| D9 `--json` | `python3 validators/check_dispatch.py --json routing docs/routing.example.json` | 2 | stderr | `usage: check_dispatch.py [-h] {units,routing} ...` and `check_dispatch.py: error: unrecognized arguments: --json` |
| D10 no command | `python3 validators/check_dispatch.py` | 2 | stderr | usage, then `check_dispatch.py: error: the following arguments are required: command` |

D6 uses a fictional harness, as `tests/test_check_dispatch.py` already does
with `unknown-harness`, so the case keeps meaning "no adapter" after #29
adds `adapters/agy/`. TC-0005's test that asserts the `agy` refusal bytes
belongs to TC-0007, not to this contract.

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

The paths below follow the owner's answers to the questions of section 5,
recorded in section 18; every answer is the recommended option (A). Paths
that follow one answer say so.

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
docs/adrs/ADR-0006-structured-validator-output.md
docs/plans/TC-0006-structured-validator-output.md
```

`validators/validator_output.py`, `validators/record_formats.py`, both new
test modules, `docs/output-formats.md`, both examples and the ADR are new.
Paths that follow one answer: `validators/check_contract.py` and
`tests/test_check_contract.py` follow question 7; `validators/record_formats.py`
keeps its library either way, and the `verdict` and `report` commands in
`check_dispatch.py` follow question 4; `skills/radiant-delegation/SKILL.md`
follows question 5; the ADR follows question 6.

`validators/dispatch_formats.py` changes only so that the routing
validation tags each error with its kind where it is built: the
`harness without an adapter` text becomes a constant, and the routing rules
gain an internal helper that returns `(kind, message)` pairs, where `kind`
is `harness-without-adapter` only for the candidate check that builds that
message (today `validate_candidates`, `dispatch_formats.py:214`, which both
schemas use). `validate_routing` stays a wrapper that returns the same
plain strings, in the same order, so `check_repository.py`, the existing
tests and every message are unchanged. No other rule of the module changes. In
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

The orchestrator-directed integration amendment at the end of this contract permits
TC-0007's entry-to-main changes to be inherited only by the explicit merge.
It does not authorize editing those read-only paths directly. TC-0006's own
diff against the merged main remains bounded by the writable list above.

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
    writes: [docs/output-formats.md, validators/README.md, docs/integration.md, docs/verification.md, docs/capabilities.md, skills/radiant-delegation/SKILL.md, docs/adrs/ADR-0006-structured-validator-output.md, docs/plans/TC-0006-structured-validator-output.md]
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
   `check_dispatch.py` and, under question 7, `check_contract.py`, each
   printing the validator result; the default output of each is rendered
   from the same findings and stays byte for byte the entry commit's.
3. `validators/record_formats.py`: `validate_verdict`, `extract_report_block`
   and `validate_report`, with tests in `tests/test_record_formats.py`.
4. Under question 4, `check_dispatch.py verdict <file|->` and
   `check_dispatch.py report <file|->`, with the protocol of `units` and
   `routing`.
5. `docs/verdict.example.json` and `docs/report.example.md`, validated by
   `check_repository.py` as it validates `docs/routing.example.json`.
6. Docs: `docs/output-formats.md` (the three formats, their field tables,
   the finding id catalog, the compatibility and versioning rules), the
   validators README, the note for Demerzel in `docs/integration.md`, one
   pointer in `docs/verification.md`, one row in `docs/capabilities.md`, the
   delegation skill pointers of question 5 and the ADR of question 6.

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
      "message": "rule 'docs-only': harness without an adapter 'unknown-harness'"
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
| `command` | The `check_dispatch.py` subcommand (`units`, `routing`, and under question 4 `verdict`, `report`); `null` for the other validators |
| `status` | `PASS` when no finding has severity `error`; otherwise the word the default output already uses: `HOLD` for `check_project.py`, `FAIL` for the others |
| `findings` | List in the order the default output lists the same messages; empty on `PASS` today |
| `findings[].id` | One id from the catalog below; it names the kind of finding, so several findings may share it |
| `findings[].severity` | `error` or `warning`; every finding the validators produce today is `error`, and only `error` makes `status` other than `PASS` |
| `findings[].location` | `null`, or exactly `{path, line}`: `path` is non-empty text, `line` an integer from 1 or `null`; the table "Location by validator" below says which value each finding takes |
| `findings[].message` | Non-empty text: exactly the text the default output prints for that finding, without the `FAIL:` or `HOLD:` prefix |
| `data` | On `PASS`, the value the default mode reports: `{"documents": n, "links": n}` for `check_repository.py`; `{"revision": "<commit>", "stack_pack": "<id>" or null}` for `check_project.py`; the value `check_dispatch.py` and `check_contract.py` print today. `null` otherwise |

Keys are printed in the order of the table, with
`json.dumps(..., ensure_ascii=False)` and one trailing newline, so the JSON
output is reproducible too.

`validate_result(data)` returns a list of error strings, empty when the
result is valid, and checks the table above plus these cross-field rules:
`command` is a subcommand of `check_dispatch.py` when `validator` is
`check_dispatch.py`, and `null` otherwise; a non-`PASS` status is `HOLD`
only for `check_project.py` and `FAIL` only for the others; every finding
id is one the catalog lists for that `validator`; `schema` and `line` are
integers and not booleans, although Python's `isinstance(True, int)` holds.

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

Under question 1, option (A): one id per check family, plus one id for the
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
| `check_dispatch.py` | `dispatch.input` | an input that cannot be read or is not JSON, and a Radiant file the command reads (`agents.json`, `requirements.json`, adapter files) that cannot be read or is invalid |
| | `dispatch.units` | the `radiant-units` block: missing, repeated, its YAML and its units |
| | `dispatch.routing` | routing content, except the next row |
| | `dispatch.routing.harness-without-adapter` | a routing candidate, in either schema, whose harness has no adapter |
| | `dispatch.verdict` | a verdict document (question 4) |
| | `dispatch.report` | a unit report block (question 4) |
| `check_contract.py` | `contract.input` | a contract, Profile or Radiant file that cannot be read |
| | `contract.content` | every rule of `task_contracts.py` |

`check_dispatch.py` takes the `harness-without-adapter` kind from the
`(kind, message)` pairs of section 4, where the message is built, never by
searching the finished text: an error that only contains the phrase, such
as case D6b's rule id, stays `dispatch.routing`. In `check_repository.py`,
routing errors of `docs/routing.example.json` stay `repository.dispatch`,
since that validator's ids are per check family.

### Location by validator

| Validator | Findings | `location` |
| --- | --- | --- |
| `check_repository.py` | Built by `check_repository.py` itself about one file it names: registry, global block, routing example, template, cards, index, card form, contracts, portability and links | `{path: <repository-relative POSIX path of that file>, line: null}` |
| | Returned as finished strings by the read-only `adapter_facts.py` (`adapters/<name>/<file>: ...`), the Constitution check, and `repository.aborted` | `null`; the message keeps naming the file, and no path is parsed out of it |
| `check_project.py` | `project.map`, including the missing map of P3, `project.pin` and `project.path` | `{path: ".radiant.json", line: null}`, relative to the project; the message names the field |
| | `project.profile` | `{path: <the engineering_profile value as written in the map>, line: null}`; the path checks run before the profile is read |
| | `project.checkout`, `project.clean` | `null`; they are about the Radiant checkout, not a project file |
| `check_dispatch.py` | Content of the input: `dispatch.units`, `dispatch.routing`, its adapter row, `dispatch.verdict`, `dispatch.report`, and `dispatch.input` for the input itself | `{path: <the path as given on the command line, - for standard input, or the default routing path as default_routing() returns it when routing has no argument>, line}` |
| | `dispatch.input` for a Radiant file the command reads | `null` |
| | `line` | the `lineno` of a `json.JSONDecodeError` of the input, which the code holds as an integer; `null` for every other finding, including restricted YAML errors, whose line counts from the start of the block, not of the file, and stays in the message |
| `check_contract.py` | `contract.content`, including the `Profile / Project practices:` rows | `{path: <the contract path as given, - for standard input>, line: null}`; a Profile row names the Profile in its message |
| | `contract.input` for the contract or the `--profile` file | `{path: <that path as given>, line: null}` |
| | `contract.input` for a Radiant file | `null` |

### Default output rendered from the findings

Each validator builds its findings first and renders both modes from them:

- `check_repository.py`: `PASS: {documents} documents; {links} local links.`
  on stdout; `FAIL:` and one message per line on stderr; for
  `repository.aborted`, the single line `FAIL: {message}` on stderr.
- `check_project.py`: the `PASS:` line of section 3 on stdout; for the first
  finding, `HOLD: {message}` on stderr, exit 1. The check stops at its first
  divergence today and keeps doing so, so a `HOLD` result has one finding.
  A failed `git` call keeps today's message, `error.stderr.strip()` of the
  `CalledProcessError` (`check_project.py:120`), not `str(error)`, as case
  P6 shows.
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
| `reasons` | List of findings with the validator result's `id`, `severity`, `location` and `message`, with the same rules (`message` non-empty text, `line` an integer and not a boolean), plus optional `fix_target`; a reason has no other key |
| `reasons[].id` | A token matching `[A-Za-z0-9][A-Za-z0-9._-]*`: a reviewer's own label such as `F1`, or a validator finding id when the reason comes from a validator |
| `reasons[].fix_target` | Optional, and omitted when absent; `null` is refused. One of the Constitution's `fixTarget` layers, written as the Constitution names them (`Frame`, `Challenge`, `Spec`, `Design`, `Plan`, `Task Contract`, `Procedure`, `Verification Rule`, `Knowledge`, `Context`, `Operational Memory`) |

`validate_verdict(data, profiles)` takes the parsed JSON value and the
profile names read from `agents.json` by the caller, as `validate_units`
takes its agents, and returns a list of error strings, empty when the
verdict is valid. `schema` is an integer and not a boolean.

A verdict holds no model ID and no time. The model goes to the provenance
line of the report, as the delegation skill requires. The time is the
recording's, which Demerzel #36's `at` already holds.

Under question 2, option (A), the three values are closed: a critique that
needs fixes before acceptance, which TC-0005 recorded as "PASS WITH FIXES",
is `FAIL` with `error` reasons, each with its `fix_target`, and the next
round confirms each fix before a `PASS`; nits are `warning` reasons of a
`PASS`. A verdict's `PASS`, `HOLD`, `FAIL` judge someone else's work; the
report's `DONE`, `HOLD`, `FAIL` below state the author's own.

### Data shape: unit report

Under question 3, option (A): one fenced `radiant-report` block, in the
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
| `status` | `DONE`, `HOLD` or `FAIL`, the Constitution's states |
| `revision` | Text matching `[0-9a-f]{40}` or `[0-9a-f]{64}`: the full commit the unit ended at |
| `changed` | Paths the unit changed, relative and normalized by the rule `writes` follows; may be empty |
| `checks` | List of mappings with exactly the keys `command`, non-empty text, and `exit`, an integer and not a boolean; may be empty |
| `reasons` | List of non-empty texts; at least one for `HOLD` and `FAIL` |

The API mirrors `extract_units_block` and `validate_units`:
`extract_report_block(markdown)` returns the block's text, `None` when the
file has no block, and raises `ValueError` when it has more than one;
`validate_report(data)` takes the value `radiant_yaml.load` returns for
that text and returns a list of error strings, empty when the block is
valid. The `report` command of section 5 turns no block, two blocks and a
restricted YAML error, with its line, into errors before `validate_report`
runs.

Authoring rules, which no validator checks: the block comes first in the
report, its `status` equals the report's `### Status`, and `revision` is
always written in double quotes, because restricted YAML refuses an unquoted
value that starts with a digit and cannot tell a quoted commit from an
unquoted one that starts with a letter. Comparing `changed` with the unit's
`writes` stays the orchestrator's readback, as the delegation skill says;
the format does not read the contract or the Markdown around the block.

### Validation commands for verdicts and reports

Under question 4, option (A), with the protocol of `units`:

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
| `--json` on `check_dispatch.py`, which already prints JSON | `--json` prints the validator result: today's success value goes under `data` and each error string becomes a finding; the default output stays today's JSON, byte for byte | Issue #36 scope names `check_dispatch.py` among the validators that gain `--json` with "status, findings with id, severity, location, message", which today's `{"errors": [...]}` lacks; its acceptance keeps the default output unchanged |
| How the default output stays unchanged | Both modes render from one findings list; messages are today's exact strings | Issue #36 acceptance; section 3 baseline |
| `status` values | The word each validator already prints: `HOLD` for `check_project.py`, `FAIL` for the others | `check_project.py:121`, `check_repository.py:183,193`; Demerzel's `pin-mismatch` reads `HOLD:` |
| `severity` | `error` and `warning`; validators emit only `error` today | Issue #36 asks for severity; a verdict needs non-blocking reasons, the nits of TC-0005's provenance |
| Usage errors | Argparse text on stderr, exit 2, in both modes | `check_dispatch.py` and `check_contract.py` today; Demerzel's `describe` |
| JSON Schema files | None; field tables plus stdlib validators | EB-06; the routing precedent |
| Verdict without model or time | Model in provenance, time in the recording | radiant-delegation provenance; Demerzel #36's `at` |
| Report and contract | The format does not compare `changed` with `writes` | Delegation skill readback |
| Demerzel compatibility tests | Tests mirror the readers of section 3 | TC-0005 section 11 |

### Questions for the owner

Each question is a plain choice; option (A) is the author's recommendation,
and sections 4, 5, 7 and 11 are written for it. The owner answered all eight
on 2026-12-03, choosing (A) each time; the answers are in
[section 18](#18-owner-decisions). Had an answer not been (A), the sections
its contract impact names would have been amended; none was, because every
answer is (A). The questions and their options stay here as the record of
what was asked.

1. **How fine finding ids are.**
   - (A) One id per check family, plus `dispatch.routing.harness-without-adapter`,
     as the catalog of section 5. Consequence: library modules keep
     returning plain strings, except the routing rules of
     `dispatch_formats.py`, which tag their errors with a kind behind a
     wrapper that keeps `validate_routing` unchanged (section 4); a consumer
     that needs a finer split asks for it with evidence.
   - (B) One id per rule, for every message of every library module.
     Consequence: the finest reading for consumers; every library module
     changes its return type, and on the order of 150 error sites (counted
     by `errors.append`, `errors +=`, `errors.extend` and `raise ValueError`
     in `validators/`) become public names.
   - Recommendation: (A), the smallest set that serves the one observed
     need (EB-01).
   - Contract impact: the catalog and the paragraph after it, section 4's
     limit on `dispatch_formats.py`, the id item of section 7 and the change
     budget of section 15.
2. **Whether the verdict set has three values or four.**
   - (A) Exactly `PASS`, `HOLD`, `FAIL`. A critique that needs fixes before
     acceptance, which TC-0005 recorded as "PASS WITH FIXES", is `FAIL` with
     `error` reasons and `fix_target`; the next round confirms each fix, as
     the delegation skill already says; nits are `warning` reasons of a
     `PASS`. Consequence: the issue's three words; a fixable finding reads as
     `FAIL` until the round that confirms the fix.
   - (B) A fourth value, `PASS_WITH_FIXES`. Consequence: matches the word
     TC-0005 used; every reader, Demerzel #36 included, must decide whether
     it accepts, and the issue's three-value set grows.
   - Recommendation: (A).
   - Contract impact: the `verdict` rule and the paragraph after the verdict
     table, the verdict refusals of section 7, the versioning rule's list of
     closed values and the note for Demerzel.
3. **Unit report format.**
   - (A) One `radiant-report` block in restricted YAML at the top of the
     Markdown Completion report. Consequence: one file, readable by people
     and by `radiant_yaml.py`; Demerzel's digest covers both.
   - (B) A sibling `.radiant/reports/<id>.json`. Consequence: plain JSON;
     two files to collect, digest and keep consistent.
   - (C) Required Markdown headings only. Consequence: no new syntax; a
     reader parses prose headings, the fragility this issue removes.
   - Recommendation: (A), the same pattern as `radiant-units`.
   - Contract impact: outputs 3 and 5, the unit report shape and API of
     section 5, the report items of section 7, `docs/report.example.md` in
     section 4 and unit TC-0006.2, and the skill pointer of question 5.
4. **How verdicts and reports are validated.**
   - (A) `check_dispatch.py verdict <file|->` and `report <file|->`, with the
     `units` protocol. Consequence: Demerzel validates through its pin, as it
     does units and routing, and keeps no format code; two more public
     commands to keep stable.
   - (B) Library functions used by the tests and `check_repository.py` only.
     Consequence: no new command; Demerzel #36 must reimplement the rules or
     store unvalidated documents, against "no format of its own".
   - Recommendation: (A).
   - Contract impact: output 4, the `command` field and the catalog's two
     ids, the commands of section 5 and the note for Demerzel, the `verdict`
     and `report` items of section 7, the `verdict` and `report` lines of
     section 11's Automated list, and unit TC-0006.2's objective and its
     `writes` of `validators/check_dispatch.py` and
     `tests/test_check_dispatch.py`.
5. **Adoption in the delegation skill.**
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
   - Contract impact: the skill path of section 4, output 6 and unit
     TC-0006.3's `writes`.
6. **ADR.**
   - (A) A new ADR, numbered as section 4 says, records the validator output
     protocol, the verdict and the report formats and their versioning rule.
     Consequence: the decision lives where `AGENTS.md` says structural
     decisions live.
   - (B) No ADR; `docs/output-formats.md` and this contract record it.
     Consequence: one document fewer.
   - Recommendation: (A).
   - Contract impact: the ADR path and numbering paragraph of section 4,
     output 6, unit TC-0006.3's `writes` and the `adr` practice of section 8.
7. **`check_contract.py`.**
   - (A) It gains `--json` too, with ids `contract.input` and
     `contract.content`. Consequence: every Radiant validator that prints a
     result shares one format; one more validator to compare byte for byte.
   - (B) Left out, with a follow-up issue. Consequence: the scope stays the
     three validators the issue names; one validator keeps a different
     protocol for now.
   - Recommendation: (A), because it already shares `check_dispatch.py`'s
     protocol and the inconsistency would otherwise need its own issue.
   - Contract impact: its paths in section 4 and unit TC-0006.1's `writes`;
     output 2; in section 5, the `validator` and `data` rows, the rendering
     list, the `--json` position rule, the catalog and the location table;
     the `--json` item of section 7; the comparison cases of section 11; and
     "the four validators" of section 15.
8. **Demerzel compatibility probe.**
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
   - Contract impact: the Demerzel input of section 3, the Demerzel
     compatibility check of section 11 and the probe criterion of section 12.

### Build order

Each step is one commit. After each, the automated checks of section 11
whose commands and files exist at that step pass: after step 1, the ones the
entry commit already has; after step 2, those plus every `--json` command;
after steps 3 and 4, the full list. New files are staged before the full
test run: `tests/test_repository.py` copies only `git ls-files` into its
fixtures.

1. **Exact output first, a preparatory commit of TC-0006.1.** Before any
   validator changes, add exact-output tests for the baseline cases of
   section 3 that no test asserts yet, and see them pass on the entry code.
   They are the regression net of step 2. Commit:
   `test(validators): add baseline exact-output tests`.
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

- [x] Without `--json`, each case of section 3 gives the same exit code and the same bytes on stdout and stderr as at the entry commit, by the cross-revision comparison of section 11; usage text is the only exception.
- [x] `--json` on `check_repository.py`, `check_project.py`, `check_dispatch.py units` and `check_dispatch.py routing`, and under question 7 `check_contract.py`, prints one validator result on stdout, nothing on stderr, and exits 0 for `PASS` and 1 otherwise.
- [x] Every result printed in the tests validates with `validate_result`; `validate_result` refuses a missing or unknown top-level key, a `status` that contradicts the severities, an unknown severity, a `location` that is neither `null` nor exactly `{path, line}`, a `line` below 1, a boolean `schema` or `line`, an empty `message`, a non-null `data` on a status other than `PASS`, and the cross-field mismatches of section 5: a `command` that does not fit the `validator`, `HOLD` from a validator other than `check_project.py` or `FAIL` from it, and an id the catalog does not list for that `validator`.
- [x] For each validator and status, the default output equals the rendering of the findings that `--json` prints for the same input.
- [x] Every finding of the validators has one id from the catalog of section 5, and its `location` follows the table "Location by validator".
- [x] In `check_dispatch.py`, a routing candidate whose harness has no adapter, in either schema, has `dispatch.routing.harness-without-adapter`, and every other routing error has `dispatch.routing`, including case D6b, whose message contains the phrase; `validate_routing` returns the same strings as at the entry commit. In `check_repository.py`, every routing example error stays `repository.dispatch`.
- [x] `check_project.py --json` gives `HOLD` with one `project.pin` finding for case P2, one `project.checkout` finding whose message is case P6's text after `HOLD: ` for case P6, and `PASS` with `data.revision` equal to the pin for case P1; `data.stack_pack` names a selected pack.
- [x] `check_repository.py` with an argument other than `--json` exits 2; with no argument its output is unchanged.
- [x] `check_dispatch.py` accepts `--json` before and after the subcommand, with the same result.
- [x] `validate_verdict(data, profiles)` refuses: an unknown or missing key at any level; a boolean `schema` or `line`; a `verdict` outside the three; a `PASS` with an `error` reason; a `HOLD` or `FAIL` without one; a `by` that is neither `orchestrator`, `human` nor one of `profiles`; a malformed contract, unit or revision; a unit of another contract; a `report_sha256` that is not 64 lowercase hex; a reason id outside its pattern; an empty reason `message`; a `fix_target` that is `null` or outside the Constitution's layers.
- [x] `extract_report_block` returns `None` without a block and raises `ValueError` with more than one; `validate_report(data)`, on the parsed block, refuses: an unknown or missing key; a `status` outside `DONE`, `HOLD`, `FAIL`; a `HOLD` or `FAIL` without reasons; an empty reason; a unit of another contract; a `revision` that does not match `[0-9a-f]{40}` or `[0-9a-f]{64}`; a path in `changed` that is absolute or not normalized; a check with a key other than `command` and `exit`, an empty command, or an `exit` that is not an integer or is a boolean.
- [x] The `report` command turns a file without a block, with two blocks, or with invalid restricted YAML into errors, the last one with its line; it does not compare the block's `status` with the report's `### Status` or check where the block sits.
- [x] Under question 4, `check_dispatch.py verdict` and `report` follow the `units` protocol, from a path or `-`, and `docs/verdict.example.json` and `docs/report.example.md` pass them and `check_repository.py`.
- [x] `check_repository.py` refuses a verdict or report example that its validator refuses, with `repository.records` in JSON mode.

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
| `adr` | EB-01 | A consumer-facing output protocol, costly to change once read | The ADR, under question 6 |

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
ENTRY=51304981b39c79830995a6d9c283ebaf54a80b1f
W=$(mktemp -d)
mkdir "$W/new" "$W/old"
git archive HEAD | tar -x -C "$W/new"
git archive HEAD | tar -x -C "$W/old"
rm -r "$W/old/validators"
git archive "$ENTRY" validators | tar -x -C "$W/old"
cp "$W/new/validators/README.md" "$W/old/validators/README.md"
```

Non-material fixture clarification (2026-12-03): keep `validators/README.md`
from the new tree in both copies. It is documentation input, not validator
code. Replacing the entire directory otherwise compares different Markdown
inputs and changes R1's link count (585 versus 581), contrary to the same-tree
requirement above. No new Python module is retained in the old tree, no
validator behavior or entry commit changes, and no extra output normalization
is allowed. This was a Build-side non-material clarification made after
owner decision 9 and is flagged for the owner's review at the PR.

In each of the two trees, from its root, run every case below and save exit
code, stdout and stderr; then compare each pair with `cmp`, all exiting 0.
Inputs outside the trees, such as the consumer fixture and the routing
files, live at one path under `$W` that both runs share. Only two
substitutions are made before `cmp`, and each is named below; every other
case is compared raw.

- R1 and R3 of section 3 with `python3 -B validators/check_repository.py`,
  and R4 with the routing example removed. R3's faults are applied
  identically to both trees. R4's message embeds the tree's resolved root,
  because `check_repository.py:20` resolves `ROOT` from `__file__`, so
  before `cmp` each tree's `Path(<tree>).resolve()` is replaced with
  `<root>` in R4's stderr.
- D1 to D8 and D6b of section 3 with relative paths, so messages naming a
  path are equal in both trees, plus `routing` with no argument and
  `XDG_CONFIG_HOME` pointing to a directory under `$W` holding a copy of
  `tests/fixtures/routing-schema1.json` as `radiant/routing.json`, and
  `units -` on standard input for every `docs/plans/TC-*.md`.
- Under question 7, `check_contract.py` on every `docs/plans/TC-*.md`, on
  `templates/task-contract.md` and on a contract without section 8.
- For `check_project.py`, P6 runs first, while the trees are not yet Git
  repositories, with `GIT_CEILING_DIRECTORIES=$W` so that no enclosing
  repository is found; the `git` call fails as in section 3, with the same
  bytes, as planning checked at the entry commit. Then each tree
  becomes a Git repository (`git init -q`, `git add -A`,
  `git -c user.name=Fixture -c user.email=fixture@example.invalid -c commit.gpgsign=false commit -q`,
  as `tests/test_integration.py` does, with fixed date variables), and the
  shared consumer fixture is pinned to that tree's own commit for P1, to
  forty zeros for P2, has no map for P3, and has a dirty checkout for one
  more case. P1's stdout is compared after replacing the 40-hex commit with
  `<rev>`.

If the entry commit's validators refuse a tree for a reason other than the
faults applied, the Build stops on HOLD and reports it.

## Focused verification

- Every item of section 7 has a test. Format tests run on data; command and
  repository tests run the real command, as `tests/test_check_dispatch.py`,
  `tests/test_repository.py` and `tests/test_integration.py` do.
- Exact-output tests assert the baseline strings of section 3 for R1's
  pattern, R3, R4, P1, P2, P6, D3, D6, D6b and D8, so the property outlives
  this contract's comparison. P6 runs with the Radiant root in a directory
  that is not a Git repository, as `tests/test_integration.py` builds
  checkouts. Every new test that needs a harness without an adapter uses a
  fictional name such as `unknown-harness`, never `agy`, which #29 adds.
- Failing-before: each new test is run before its implementation and seen to
  fail, and the Completion report shows each run. Tests of new modules fail
  with `ModuleNotFoundError`, which proves only that they reach the new
  code; each rule's own proof is its mutation below.
- Mutation proof, after each commit and one change at a time: render the
  default `PASS` line from a changed template; print the result on stderr in
  JSON mode; return `PASS` with an `error` finding; return `FAIL` instead of
  `HOLD` for `check_project.py`; drop `location`; give every routing error
  `dispatch.routing`; choose the adapter id by searching the message for the
  phrase; use `str(error)` for a failed `git` call; accept a boolean
  `exit`; print the result without `--json`; ignore `--json`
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
  `harness without an adapter`. Under question 8, the Build confirms these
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
  the owner's answers in section 18, reruns the cross-revision comparison
  itself, and writes one
  reason of its own verdict in the new format as a consumer would.
- Launched and collected by the orchestrator, never by the Build. The
  orchestrator records role, capability, harness, full model ID and command
  in the Completion report's provenance.
- External prerequisites: the chosen harness installed and authenticated on
  the owner's machine.

# 12. Acceptance criteria

The task can only be declared `DONE` when:

- [x] the cross-revision comparison of section 11 exits 0 for every case, so the default output of every validator is the entry commit's (issue #36);
- [x] `python3 -m unittest discover -s tests -v` passes, with every format rule of section 7 tested and every printed result validated by `validate_result` (issue #36: "Schemas documented and tested");
- [x] `docs/output-formats.md` documents the validator result, the finding id catalog, the verdict and the unit report with every field and value of section 5, and the versioning rule;
- [x] `docs/verdict.example.json` and `docs/report.example.md` pass their validators and `check_repository.py`;
- [x] the Demerzel compatibility tests of section 11 pass, and the probe of question 8, chosen by owner decision 8, is reported;
- [x] `docs/integration.md` has the note for Demerzel, linking faelplg/demerzel#36;
- [x] `git diff --name-only <entry>..HEAD` shows no file outside the Allowed scope and no Demerzel change;
- [ ] all applicable checks in section 11 pass (local checks pass; independent fix confirmation is pending);
- [x] there was no change outside the Allowed scope;
- [x] relevant limitations are recorded;
- [x] the final evidence was read, not just presumed from the exit code.

# 13. HOLD conditions

Stop and ask for a decision when:

- a question of section 5 has no answer recorded in section 18 at
  activation, or the Build would need to depart from an answer;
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
  `dispatch_formats.py` and add the internal `(kind, message)` helper of
  section 4 behind an unchanged `validate_routing`;
- update directly affected tests and pointers.

The agent may not, without HOLD:

- change a message, the units or routing formats, or a format of another
  module;
- add finding ids, keys, values, commands or options that section 5 and the
  owner's answers do not name;
- refactor validators beyond what the findings need.

# 16. Completion report

### Status

`DONE` - local Build return after the owner-authorized HOLD resolution.
The contract stays `VERIFY`; independent critique and acceptance belong to
the orchestrator. No push or PR was performed. The orchestrator-directed main integration
and post-merge verification are complete.

### Changed

- `26b86bf`: activate this contract at the authorized entry and reserve ADR-0006.
- `a0805d6`: exact-output regression net in `tests/test_repository.py:381`,
  `tests/test_integration.py:463` and `tests/test_check_dispatch.py:201`.
- `92c6ec3`: `validators/validator_output.py:1` defines schema 1, findings,
  validation and rendering; all four CLI scripts use the same findings for
  both modes; `validators/dispatch_formats.py:203` tags adapterless candidates
  at construction. `tests/test_validator_output.py:1` covers both renderings,
  locations, categories, strict result refusals and usage behavior.
- `27884c7`: `validators/record_formats.py:1` validates verdicts and reports;
  `validators/check_dispatch.py:79` adds the public commands;
  `validators/check_repository.py:158` validates the two examples.
  `tests/test_record_formats.py:1` covers strict rules and real CLI behavior.
- `91b3921`: apply owner decision 9, replacing only the two module links.
- `20d54c4`: record the passing resolution, identical-README fixture
  clarification and main-drift amendment; `cbdfcb9` merges PR #81 locally.
- Final evidence update: record merged checks, mutation reruns and scope readback.
- Documentation unit: `docs/output-formats.md:1` defines every field, value,
  id, location and compatibility rule; `docs/adrs/ADR-0006-structured-validator-output.md:1`
  records the decisions. The validators README and three bounded pointers
  make them discoverable. Delegation skill 0.2.3 adopts the producer pointers.

### Verification evidence

Local environment: Python 3.13.14 and Git; standard library only. Procedure:
`skills/radiant-cycle/SKILL.md` version 0.1.6 at entry
`51304981b39c79830995a6d9c283ebaf54a80b1f`, Execute a delivery mode;
delegation provenance follows version 0.2.2 read at entry. No subagents.

```text
Baseline before validator changes:
  python3 -m unittest discover -s tests -v: 252 tests, OK, 1 skip.
  The initial PinExactOutputTests inherited existing IntegrationTests;
  removing that duplicate collection leaves the same original tests intact.
Failing-before, new modules:
  unittest discover -s tests -p test_validator_output.py -v:
    exit 1, ModuleNotFoundError: validator_output.
  unittest discover -s tests -p test_record_formats.py -v:
    exit 1, ModuleNotFoundError: record_formats.
TC-0006.1:
  full suite: 226 tests, OK, 1 skip; restored JSON tests: 7, OK.
TC-0006.2:
  full suite: 235 tests, OK, 1 skip; restored record tests: 9, OK.
Original Build local gates before the HOLD-resolution round:
  PYTHONDONTWRITEBYTECODE=1 python3 validators/check_repository.py: exit 0.
  Same with --json: exit 0; output passes validate_result.
  python3 -m unittest discover -s tests -v: 235 tests, OK, 1 skip.
  python3 validators/check_contract.py <this contract>: exit 0.
  python3 validators/check_dispatch.py units <this contract>: exit 0.
  python3 validators/check_dispatch.py routing docs/routing.example.json: exit 0.
  Same with --json before routing: exit 0; result validates.
  python3 validators/check_dispatch.py verdict docs/verdict.example.json: exit 0.
  python3 validators/check_dispatch.py report docs/report.example.md: exit 0.
  Additional --json checks: contract, units, verdict, report all exit 0;
    every output passes validate_result.
  git diff --check and git diff --cached --check: exit 0.
Cross-revision comparisons at baseline, after .1 and after .2:
  34 comparisons each, all exit/stdout/stderr pairs equal against entry.
  R1, R3, R4; D1-D8, D6b; routing at default XDG path;
  units stdin and check_contract on all seven TC files;
  check_contract on template and missing section 8;
  P6 before git init, P1/P2/P3 and dirty checkout after git init.
  Only R4 tree-root stderr and P1 revision stdout were normalized.
  On those comparison trees the old repository validator passes before faults.
Owner-authorized HOLD resolution, rerun on 2026-12-03 before main merge:
  Commit 91b3921 replaces only the two module links with code paths.
  Full section 11 comparison: exit 0, all 34 exit/stdout/stderr pairs equal.
  R1: both validators exit 0, stdout PASS: 74 documents; 585 local links.
  Every case after R1 runs, including the contract, stdin and project cases.
  Both trees keep the same validators/README.md documentation input, as the
  explicit fixture clarification above requires; old Python files still
  come only from entry 51304981b39c79830995a6d9c283ebaf54a80b1f.
  All 15 local gate commands exit 0; unittest: 235 tests, OK, 1 skip.
  JSON outputs from every validator-result gate pass validate_result.
  The two compatibility checkboxes are restored against this evidence.
Orchestrator-directed main integration and final verification on 2026-12-03:
  git merge --no-ff origin/main: exit 0, merge commit cbdfcb9.
  Merged origin/main 3c320d4657e26539e4519504323104362b9411b2 (PR #81).
  No manual conflict resolution; all three overlapping files auto-merged.
  git diff 20d54c4..cbdfcb9 -- validators/: empty, confirming main did not
    change the validator code or its README.
  Full section 11 comparison on the merged tree: exit 0, all 34 pairs equal
    against entry 51304981b39c79830995a6d9c283ebaf54a80b1f.
  R1: both exit 0, stdout PASS: 78 documents; 628 local links.
  All 15 gate commands listed above exit 0 on the merged tree:
    check_repository, check_contract, dispatch units/routing/verdict/report,
    every listed --json variant, unittest, both Git whitespace checks.
  Full unittest suite: 241 tests, OK, 1 skip (optional PyYAML absent).
  All 17 section 11 mutations rerun: each rejected by its named test below.
  Every mutation restored to its original bytes. The full 15-command gate
    set rerun after restoration: all exit 0; 241 tests, OK, 1 skip.
  JSON gate outputs pass validate_result; no mutation is left in the tree.
  D9, D10, P4 and P5 are usage cases; their new argparse text is exempt.
Readback:
  git diff --name-only <entry>..HEAD and git status --porcelain:
    TC-0006 changes remain within section 4; no consumer or generated edits.
    Final own-change scope is checked with git diff --name-only origin/main..HEAD;
    the entry-to-main changes are separately attributed to the orchestrator-directed
    TC-0007 merge. Adapter and other read-only-path changes are inherited
    from that merge only, as the integration amendment permits.
  Both examples, the field tables, id catalog and final JSON PASS/FAIL/HOLD
    outputs were read; unit tests compare messages, streams and exit codes.
```

Mutation proof, one mutation at a time after the respective implementation
commit, then restoration of the exact original bytes. Each named test failed
with a nonzero unittest exit, and the restored module suites passed:

| Mutation | Test that rejected it |
| --- | --- |
| Change default PASS template | `JsonCommandTests.test_repository_families_and_aborted` |
| JSON to stderr | `JsonCommandTests.test_dispatch_renderings_positions_and_locations` |
| PASS with error finding | `ResultFormatTests.test_valid_results_and_reproducible_json` |
| Project FAIL instead of HOLD | `JsonCommandTests.test_project_families_stack_pack_and_git_failure` |
| Drop location | `ResultFormatTests.test_valid_results_and_reproducible_json` |
| All routing ids generic | `JsonCommandTests.test_dispatch_renderings_positions_and_locations` |
| Classify by searching message phrase | `JsonCommandTests.test_dispatch_renderings_positions_and_locations` |
| Use str(error) for failed Git | `JsonCommandTests.test_project_families_stack_pack_and_git_failure` |
| Print result without --json | `JsonCommandTests.test_dispatch_renderings_positions_and_locations` |
| Ignore --json after command | `JsonCommandTests.test_dispatch_renderings_positions_and_locations` |
| Accept boolean check exit | `ReportTests.test_keys_and_types` |
| Accept PASS verdict with error | `VerdictTests.test_verdict_refusals` |
| Accept HOLD verdict without reasons | `VerdictTests.test_verdict_refusals` |
| Accept another report status | `ReportTests.test_keys_and_types` |
| Accept two report blocks | `ReportTests.test_accepted_records_and_extraction` |
| Accept short revision | `VerdictTests.test_verdict_refusals` |
| Accept unknown verdict key | `VerdictTests.test_keys_at_every_level` |
| Skip successful units payload checks | `SuccessfulPayloadTests.test_units_payload` |
| Skip successful routing payload checks | `SuccessfulPayloadTests.test_routing_payload` |
| Skip verdict payload validator | `SuccessfulPayloadTests.test_verdict_payload` |
| Skip report payload validator | `SuccessfulPayloadTests.test_report_payload` |
| Skip successful contract payload checks | `SuccessfulPayloadTests.test_contract_payload` |
| Ignore verdict profile input failure | `SuccessfulPayloadTests.test_verdict_profile_input_failure` |

Demerzel probe: read only, with `git show` at
`67215da9f0b0c5b1beca1451f161872ff7d62645`, its recorded current
`origin/main`. `src/radiant/validators.ts:60,64-78` still reads the full pin
from PASS stdout and HOLD stderr; `:96-142` reads units/errors; `:144-194`
reads rules/default and matches `NO_ADAPTER` from `:28`.
`src/core/commands/collect.ts:32` still hashes report content through
`src/core/project.ts:16-17`, lowercase hex SHA-256. No consumer command,
consumer edit, pin bump, network call or external write was made.

### Independent critique round 1 and fix response (2026-12-03)

The orchestrator supplied the independent critique and validated all five
findings. Its reported prose verdict was "PASS WITH FIXES". This is the
historical report wording, not a fourth value in the published verdict
format. All five findings were addressed locally; independent confirmation
of the fixes remains the orchestrator's next step.

| Finding | Change and evidence |
| --- | --- |
| 1, major: merge attribution | `63e70e3` uses the critic's orchestrator-directed amendment and corrects every merge-authorization echo. Owner decision 9 covers only the comparison HOLD. The merge is subject to owner ratification at PR review and merge; the README fixture clarification is explicitly flagged for owner review. |
| 2, minor: CLI assertion gaps | `43d0ed6` asserts return code 1, empty stderr and validate_result for missing-file JSON results; verifies --json before verdict/report; tests repository.constitution and Radiant dependency failures with null locations; asserts exact project.profile/clean/map/checkout locations. |
| 3, minor: direct test execution | `43d0ed6` moves unittest.main to the end of all three named files; direct runs include DispatchExactOutputTests, PinExactOutputTests and RepositoryExactOutputTests. |
| 4, minor: consumer note | `63e70e3` adds the Note for Demerzel subsection with all four capabilities of section 5 and one pointer sentence in integration. |
| 5, nit: historical provenance | `63e70e3` restores the original Build's HOLD state from 2844d60 and retains the later DONE return separately. |

Fix-round verification, on the tree with all five fixes:

```text
Focused tests:
  unittest discover -s tests -p test_validator_output.py -v: 9 tests, OK.
  unittest discover -s tests -p test_record_formats.py -v: 9 tests, OK.
Direct execution with -v:
  python3 tests/test_check_dispatch.py: 22 tests, OK.
  python3 tests/test_integration.py: 38 tests, OK.
  python3 tests/test_repository.py: 34 tests, OK.
Full cross-revision comparison: all 34 exit/stdout/stderr pairs equal,
  against entry 51304981b39c79830995a6d9c283ebaf54a80b1f; exit 0.
  R1: both exit 0, stdout PASS: 78 documents; 629 local links.
All 17 required mutations: caught by the named tests in the table above;
  restored to the original bytes before final gates, no validator diff.
All 15 local gate commands: exit 0, including repository, contract,
  dispatch units/routing/verdict/report, their listed --json variants,
  full unittest discovery, and both Git whitespace checks.
Full unittest discovery after restoration: 243 tests, OK, 1 skip
  (optional PyYAML absent). Every JSON gate result passes validate_result.
Scope readback: fix-round changes affect only the five named test files,
  output-formats.md, integration.md and this contract. Validator code,
  consumer files, adapters and generated files are unchanged by this round.
```

### Copilot PR #83 payload-validation fix (2026-12-03, 17:09 BRT)

The orchestrator judged the [Copilot review comment](https://github.com/faelplg/radiant/pull/83#discussion_r4790213245)
valid: successful dispatch and contract data previously accepted arbitrary
dictionaries. The exact example
`result("check_dispatch.py", "routing", [], {"unexpected": True})` now
produces validation errors. The explicit non-material amendment below keeps
this tightening within the already documented payload contract.

- `c364d90`, `validators/validator_output.py:116`: check successful units,
  routing and contract containers/types; lazily reuse verdict/report
  validators. Verdict profiles come from the same registry as the dispatch
  command, and unreadable/invalid JSON profile input is refused.
- `tests/test_validator_output.py:63`: cover every new missing/unknown key
  and type refusal, the exact review example, record validation, all
  registered verdict authors, profile input failures and accepted real CLI
  payloads. Tests also prove that routing checks remain shallow.
- `docs/output-formats.md:63`: describe payload shapes and what
  `validate_result` checks. No CLI renderer, message or exit code changes.

```text
Failing-before: unittest discover -s tests -p test_validator_output.py -v:
  15 tests, 24 failures; malformed successful payloads were accepted.
Focused verification after implementation and profile-input cases:
  16 tests, OK; each real --json result passes validate_result.
Precommit full gates: all 15 commands exit 0; unittest: 250 tests, OK,
  1 skip (optional PyYAML absent).
Mutation proof after c364d90:
  All 17 existing mutations caught, plus six new mutations in the table
  above: units, routing, verdict, report and contract payload checks, and
  verdict profile-input refusal. All 23 caught by their named tests.
  The helper mutate-tc0006.py in the external Build staging directory has
  a payloads mode for the six new checks; no helper artifact enters Git.
  Every mutation restored to the original committed bytes.
Final gates after restoration and final report:
  All 15 commands exit 0: repository, contract, units/routing/verdict/report,
  all listed --json variants, full unittest discovery and both Git
  whitespace checks. JSON gate output passes validate_result.
  Full suite: 250 tests, OK, 1 skip (optional PyYAML absent).
Full cross-revision comparison on the final tree:
  All 34 exit/stdout/stderr pairs equal; exit 0, against entry
  51304981b39c79830995a6d9c283ebaf54a80b1f.
  R1: both exit 0, stdout PASS: 78 documents; 629 local links.
Syntax: both changed Python files parse under Python 3.9 grammar;
  no live Python 3.9 interpreter was available in this round.
Scope: only validator_output.py, test_validator_output.py, output-formats.md
  and this contract's amendment/section 16 changed in this round.
No push, PR comment or other external write was performed.
```

### Engineering notes

- Family ids and explicit source locations keep messages in one place.
  Routing retains a plain-string compatibility wrapper; its tagged candidate
  message is converted to `(kind, message)` before CLI classification.
- Verdict/report validation is strict but does not judge truth, compare a
  report to its contract or store anything. The examples are fictional.
- Non-material test-harness clarification (2026-12-03): the existing
  `runpy` Profile read-failure fixture adds the script directory to `sys.path`
  to import the new shared module. This is needed to keep testing the same
  read failure; no product behavior or acceptance criterion changes.
- The activation recapture used Python 3.13.14, correcting the copied Python
  version in the activation narrative. The planning Python 3.14 baseline
  remains historical. Repository counts follow the tested tree, not a
  frozen number. All output messages retain one construction site.

### Remaining limitations

- Independent confirmation of the round 1 fixes, a consumer-authored verdict,
  and orchestrator acceptance remain pending. No claim of contract DONE or CI.
- The orchestrator-directed main merge and Build-side README fixture
  clarification are flagged for owner review; the merge needs ratification
  at PR review and merge. Owner decision 9 authorized only the link fix.
- Python 3.9 was not installed for a live run. New modules parse under its
  grammar; the configured CI owns the real Python 3.9 execution. One existing
  test skips because optional PyYAML is absent; it compares the restricted
  reader against a full parser. PyYAML is not a runtime dependency.
- The orchestrator owns push/PR metadata: assignee `faelplg`, exactly the
  `feat` type label and `Closes #36`, then the existing issue/project flow.
- The living-page update in `faelplg/design-systems` stays outside this
  Build, as section 6 requires. The orchestrator tracks its follow-up issue;
  no network or external-system access was authorized here.

The earlier documentation-link HOLD is resolved by owner decision 9. The
README fixture clarification preserves identical Markdown inputs without
changing the entry validators or retaining any new Python module. Historical
failure evidence remains in `2844d60`; final comparison evidence above
supersedes that incomplete run.

### Learn Back candidate

- Explicit error kinds avoid false adapter classifications when user text
  repeats a diagnostic phrase; Demerzel #36 can use that structured id after
  an explicit pin bump. No consumer reuse has yet been demonstrated.

### Provenance

- Build, `radiant-dev`, capability `standard`, harness `codex`, effective
  model `gpt-6.1-sol`, effort `medium`, state `HOLD` (final fixture refusal), dispatch identifier `01a23d1a-6a59-7cb0-9641-53590dac6366`.
  The local rollout confirms model and effort. Original Build interim usage
  snapshot:
  context 139285 tokens; cumulative round volume 4219150 tokens including
  cached input. Final duration/usage is absent until the round completes;
  these are runtime counters, not billed cost.

- HOLD-resolution and integration round, `radiant-dev`, capability `standard`,
  harness `codex`, effective model `gpt-6.1-sol`, effort `medium`, state `DONE`
  (local Build return; contract `VERIFY`). Same dispatch identifier as above.
  Resumed-round usage and duration were not collected; no billed-cost claim.

- Independent critique round 1 (orchestrator-supplied provenance): role
  `radiant-verifier`, capability `deep`, harness `agy` version `1.5.23`,
  full model ID `gemini-4-neon-high`, command
  `agy --model gemini-4-neon-high --mode plan`, reported verdict
  "PASS WITH FIXES"; findings 1 to 5 addressed above. Launched by the
  orchestrator on a vendor different from the Codex Build. The orchestrator
  reports that Claude through agy was out of quota until about 18:55 BRT.
  Usage and duration were not supplied. No independent recheck was launched
  by the Build.
- Critique-fix Build round, `radiant-dev`, capability `standard`, harness
  `codex`, effective model `gpt-6.1-sol`, effort `medium`, local state `DONE`;
  contract remains `VERIFY` pending independent fix confirmation and owner
  ratification. Usage and duration not collected for this resumed round.

- Copilot PR #83 review (orchestrator-supplied): the linked comment identifies
  the malformed successful-payload acceptance; the orchestrator judged it
  valid. No full Copilot model ID, usage or duration was supplied. The Build
  did not post a PR reply or launch an independent acceptance round.
- Payload-validation fix round, `radiant-dev`, capability `standard`, harness
  `codex`, effective model `gpt-6.1-sol`, effort `medium`, local state `DONE`;
  contract stays `VERIFY`. Resumed-round usage and duration not collected.

# 17. Completion rule

> **Do not declare DONE because the code looks right. Declare DONE only when the observable criteria, the applicable engineering and the verification evidence converge.**

# 18. Owner decisions

Source of entries 1 to 8: the owner's message in chat of 2026-12-03 at 14:51
BRT, answering the eight questions of section 5. Each entry is the
recommended option (A) of the question with the same number, quoted in the
owner's Portuguese with a faithful English translation. These answers do not
authorize the Build; Build authorization and activation are recorded
separately when the owner gives them.

1. **`2026-12-03`:** Finding id granularity: option (A). "um id por família
   de checagem" ("one id per check family"). **Contract impact:** the
   catalog and the paragraph after it, section 4's limit on
   `dispatch_formats.py`, the id item of section 7 and the change budget of
   section 15.
2. **`2026-12-03`:** Whether the verdict set has three values or four:
   option (A). "só PASS, HOLD e FAIL" ("only PASS, HOLD and FAIL").
   **Contract impact:** the `verdict` rule and the paragraph after the
   verdict table, the verdict refusals of section 7, the versioning rule's
   list of closed values and the note for Demerzel.
3. **`2026-12-03`:** Unit report format: option (A). "bloco YAML no topo do
   Markdown" ("a YAML block at the top of the Markdown"). **Contract
   impact:** outputs 3 and 5, the unit report shape and API of section 5,
   the report items of section 7, `docs/report.example.md` in section 4 and
   unit TC-0006.2, and the skill pointer of question 5.
4. **`2026-12-03`:** How verdicts and reports are validated: option (A).
   "comandos verdict e report no check_dispatch.py" ("verdict and report
   commands on check_dispatch.py"). **Contract impact:** output 4, the
   `command` field and the catalog's two ids, the commands of section 5 and
   the note for Demerzel, the `verdict` and `report` items of section 7, the
   `verdict` and `report` lines of section 11's Automated list, and unit
   TC-0006.2's objective and its `writes` of `validators/check_dispatch.py`
   and `tests/test_check_dispatch.py`.
5. **`2026-12-03`:** Adoption in the delegation skill: option (A). "a skill
   passa a pedir os formatos" ("the skill starts requiring the formats").
   **Contract impact:** the skill path of section 4, output 6 and unit
   TC-0006.3's `writes`.
6. **`2026-12-03`:** ADR: option (A). "escreve o ADR" ("write the ADR").
   **Contract impact:** the ADR path and numbering paragraph of section 4,
   output 6, unit TC-0006.3's `writes` and the `adr` practice of section 8.
7. **`2026-12-03`:** `check_contract.py`: option (A). "check_contract.py
   ganha --json" ("check_contract.py gets --json"). **Contract impact:** its
   paths in section 4 and unit TC-0006.1's `writes`; output 2; in section 5,
   the `validator` and `data` rows, the rendering list, the `--json`
   position rule, the catalog and the location table; the `--json` item of
   section 7; the comparison cases of section 11; and "the four validators"
   of section 15.
8. **`2026-12-03`:** Demerzel compatibility probe: option (A). "faz a sonda
   só leitura no Demerzel" ("run the read-only probe of Demerzel").
   **Contract impact:** the Demerzel input of section 3, the Demerzel
   compatibility check of section 11 and the probe criterion of section 12.

9. **`2026-12-03`, 15:53 BRT:** HOLD resolution: option (A).
   "No TC-0006, vai de A: troca os links por caminhos de código"
   ("On TC-0006, go with A: replace the links with code paths").
   **Contract impact:** replace only the two module links in
   `docs/output-formats.md` with inline code paths, preserving section 11's
   comparison fixture and entry commit. Move back to `VERIFY`; rerun the
   full comparison and gates before restoring the two compatibility boxes.

## Amendment: orchestrator-directed TC-0007 integration (2026-12-03)

The orchestrator's follow-up Build instructions direct merging `origin/main`
with a merge commit after the HOLD-resolution checks pass (the owner answered
only the comparison HOLD in decision 9; the owner did not separately authorize
this merge). PR #81 landed TC-0007 at `3c320d4657e26539e4519504323104362b9411b2`,
adding the agy adapters, routing example, documentation and tests without
changing `validators/`. The three overlapping paths are `docs/capabilities.md`,
`docs/integration.md` and `tests/test_check_dispatch.py`; the orchestrator
judges this drift non-material and resolves section 13's main-drift HOLD
condition by absorbing `origin/main`, subject to owner ratification at PR
review and merge. ADR-0006 remains free of collision; TC-0007 owns ADR-0005.
The entry commit and cross-revision comparison of validator behavior remain
unchanged. The README fixture clarification keeps documentation input equal;
it does not retain new validator code. Changes inherited from this merge
are attributed to TC-0007 rather than to TC-0006's writable scope. The final
readback compares TC-0006's own changes with the merged `origin/main` as well
as accounting for all inherited changes against the entry commit.

Post-merge readback: `cbdfcb9` absorbed all three overlapping files without
manual edits. Both ADRs coexist at their assigned numbers. The final
comparison still uses the original entry validators; all 34 cases pass on
the merged tree. All local gates and all 17 required mutations pass their
expected outcomes; no unresolved implementation HOLD remains. Independent
critique and orchestrator acceptance still keep the contract in `VERIFY`.

## Amendment: successful result payload validation (2026-12-03, 17:09 BRT)

Source: Copilot's [PR #83 review comment](https://github.com/faelplg/radiant/pull/83#discussion_r4790213245),
judged valid by the orchestrator and passed to this Build as a bounded fix.
Section 5's `data` row already defines successful units, routing, verdict,
report and contract payloads, but `validate_result` checked only repository
and project payloads. Tightening those existing shapes is a non-material
clarification; no goal, output, finding id or CLI protocol changes.

For successful dispatch data, check exactly `{units}` containing a list of
objects; exactly `{schema, rules, default}` with integer schema 1 or 2,
object-list rules and a non-empty default object list with string harnesses;
the existing verdict validator using the command's registered profiles; and
the existing report validator. Routing checks stay shallow and do not rerun
routing policy validation. A successful contract payload has exactly
`template_version` (string or null) and `practices` (list of strings).
Lazy record-validator imports avoid the shared-helper import cycle.
Rendering and CLI exit codes remain unchanged; tests, per-payload mutation
proofs, all gates and the 34-case entry comparison verify that boundary.
