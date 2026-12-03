# Validators

Requirements: Python 3.9+ and Git. No external packages.

- `python3 validators/check_repository.py`: document integrity, local
  links/anchors, a single Constitution, Core portability and coherence between
  delegable profiles and each adapter's capability map, requirements and the
  adapters' `provides.json`, the template's units example and the routing
  example. It also validates practice cards, the catalog index and the practice
  ids in the Task Contract template's example. It applies the contract rules
  below to `docs/plans/TC-[0-9][0-9][0-9][0-9]-*.md`, against the catalog
  only, prefixing errors with each contract path. Practice citations stay
  optional. Read-only.
- `radiant_yaml.py` reads the restricted YAML of `radiant-units` blocks, and
  `dispatch_formats.py` validates units, adapter declarations and both routing
  schemas. `adapter_facts.py` is the shared adapter discovery and fact reader
  used by the dispatch and repository gates and the subagent renderer.
- `routing_resolution.py` supplies the reference `fold` and `resolve` library
  functions described in [routing](../docs/routing.md#how-they-are-applied).
  It adds no command or backend launch mechanism.
- `python3 <radiant-root>/validators/check_project.py <project-root>`: checks
  `.radiant.json`, the pin, a clean checkout, local paths and any
  [stack pack declaration](../docs/integration.md#project-map) in the
  Engineering Profile. The stack index is required; unknown, malformed or
  repeated selections are refused. A selected pack is appended to the PASS
  line without changing its prefix; no selection keeps the current output.
  Profile sections, overrides and pack structure are not validated. Read-only;
  divergences produce `HOLD` and exit 1. Structural success does not activate
  contracts.
- `python3 <radiant-root>/validators/check_dispatch.py units <contract|->` and
  `python3 <radiant-root>/validators/check_dispatch.py routing [<routing.json>]`:
  validate a contract's `radiant-units` block, read from the path or from
  standard input, and the user's routing rules, at the
  [routing](../docs/routing.md#where-they-live) path when omitted. Read-only.
  Success exits 0 and prints JSON: parsed units, unchanged parsed schema 1
  routing, or a derived view for schema 2. That view has
  `{"schema": 2, "rules": [...], "default": [...]}` with `use` candidates and
  optional approval/why fields, so existing consumers can read it. It is not
  the original policy/resolution document. Validation precedes folding;
  schema 2 refuses an effort outside the adapter's list, while schema 1
  preserves its existing checks and output bytes. Invalid content prints
  `{"errors": [...]}` and exits 1; a usage error exits 2. The
  [routing guide](../docs/routing.md#schema-2) defines the fields and migration.

- `python3 <radiant-root>/validators/check_contract.py <contract|-> [--profile <path>]`:
  validates one contract from a path or standard input. The explicit Profile
  contributes ids from its `Project practices` table; card links are compared,
  never opened. This is opt-in for consumers; adoption does not change the pin
  gate or dispatch gate. Read-only.
  Success prints `{"template_version": "0.4", "practices": ["tdd"]}` and exits
  0; an absent version prints JSON `null`, and practices keep table order.
  Invalid content or an unreadable contract or Profile prints
  `{"errors": [...]}` and exits 1; usage errors exit 2.

The contract rules live in `task_contracts.py`: sections `8. Engineering Check`
and `12. Acceptance criteria` are required. The Baseline table needs at least
one `REQUIRED` or `APPLICABLE` row with a known EB id and a decided status;
acceptance needs a concrete checklist item beyond placeholders and the four
fixed generic items in the form. Optional `### Practices` citations accept
bare ids, backticked ids, or links with backticked ids to relative paths ending
in `<id>.md`, without a scheme, query or fragment. Unknown and repeated ids,
invalid cells and empty Practices tables are refused. Profile project ids must
be valid, unique and distinct from catalog ids. From `Template version` `0.4`,
`18. Owner decisions` needs a non-blank body without the unedited date
placeholder; `None.` is accepted. Versions compare numerically and cannot
exceed this checkout's template. Fenced blocks are ignored; repeated required
headings and Practices headings are refused. Errors name the section and the
relevant id or field, and all content errors are returned together.

The semantic limits and the review of the paths are in
[Verification](../docs/verification.md). The checks do not validate factual
truth, AIKM egress policy, product execution or a model's obedience.

## Structured results and records

All four validators accept `--json`, printing a
[validator result](../docs/output-formats.md#validator-result) on stdout with
no stderr, exit 0 for `PASS`, 1 for project `HOLD` or other `FAIL`.
Argparse usage errors still exit 2 with text on stderr. Dispatch accepts
`--json` before or after its subcommand; project and contract accept it in
any position. Repository accepts only `--json`; other arguments exit 2.
Without the option, existing output bytes, streams and exit codes are
preserved, except usage text and previously ignored repository arguments.

`validator_output.py` owns finding ids, result validation and JSON rendering.
`record_formats.py` validates the [verdict](../docs/output-formats.md#verdict)
and [unit report](../docs/output-formats.md#unit-report) formats.

```sh
python3 validators/check_dispatch.py verdict docs/verdict.example.json
python3 validators/check_dispatch.py report docs/report.example.md
python3 validators/check_dispatch.py --json verdict docs/verdict.example.json
python3 validators/check_dispatch.py report - --json < docs/report.example.md
```

These commands use the units protocol by default: parsed data or
`{"errors": [...]}` on stdout, exit 0 or 1. The repository gate validates both
examples. No consumer gate requires either record; no command stores one.
See the [finding catalog and compatibility rules](../docs/output-formats.md).
