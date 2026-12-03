# ADR-0006: structured validator output, verdicts and unit reports

- Date: 2026-12-03
- State: accepted design decisions; Build awaiting independent acceptance
- Owner: Fael
- Originating Radiant revision: `51304981b39c79830995a6d9c283ebaf54a80b1f`
- Implementation: [TC-0006](../plans/TC-0006-structured-validator-output.md)

## Context

Demerzel reads default validator output and currently identifies an
adapterless harness by a message phrase. It also needs to store reviewer
verdicts without defining its own format. Human prose has used inconsistent
judgments such as "PASS WITH FIXES". Consumers pin Radiant, so default output
must stay compatible while an explicit format becomes available.

## Decisions

The owner chose all eight options A in TC-0006 section 18 and authorized the
Build separately. ADR-0005 belongs to TC-0007; this decision uses ADR-0006.

- Add opt-in `--json` to all four validators, using one schema 1 result and
  renderer, with status, ordered findings and successful data.
- Assign finding ids per check family, plus the observed consumer distinction
  `dispatch.routing.harness-without-adapter`, tagged where the error is built.
- Render both modes from the same findings, preserving default messages,
  streams and exit codes. Usage text can list the new options and commands;
  repository arguments other than `--json` now exit 2 instead of being ignored.
- Define verdicts as exactly `PASS`, `HOLD`, `FAIL` with reasons. Fixes needed
  before acceptance mean `FAIL`; warning-only nits permit `PASS`.
- Put one restricted YAML `radiant-report` block at the top of the existing
  Markdown Completion report, followed by section 16's prose. The report's
  own status remains `DONE`, `HOLD`, `FAIL`.
- Expose read-only `check_dispatch.py verdict` and `report` commands. Validate
  the examples in the repository gate; do not require records at consumer gates.
- Adopt format pointers in delegation skill version 0.2.3. Keep model IDs in
  report provenance, timestamps and digests with the recording consumer.
- Define fields and rules in [output formats](../output-formats.md) and
  standard library validators, without new dependencies or JSON Schema files.

Readers ignore unknown keys. Optional fields and new finding ids preserve
schema 1; removed/renamed fields, changed meanings or new closed status,
severity or verdict values require schema 2. Radiant strictly validates
verdict/report writers at the same pin.

## Consequences and boundaries

Consumers can adopt structured results without parsing prose, after an
explicit pin bump. Existing Demerzel readers retain their default protocols.
[Demerzel #36](https://github.com/faelplg/demerzel/issues/36) owns storage;
Radiant does not compute digests, record verdicts, change consumer files or
pins, or add backend hooks. Orchestrators still check report status/prose and
changed paths against the contract. Format validity does not prove truth.

The [tests](../../tests/test_validator_output.py),
[record tests](../../tests/test_record_formats.py) and TC-0006 section 16
record CLI behavior, strict refusals, mutation proofs and comparisons with
the entry revision. Independent critique and final acceptance remain the
orchestrator's responsibility.
