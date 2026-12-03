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

# Example Completion report

This fictional report illustrates the structured header; its check is not
execution evidence from Radiant. The remaining prose follows section 16 of
the Task Contract template.

### Status

`DONE`

### Changed

- `src/sources/fetch.py`: validate source content before accepting it.
- `tests/sources/test_fetch.py`: cover refusal of invalid source content.

### Verification evidence

`bun run check`: exit 0 in this fictional example.

### Engineering notes

Standard library validation keeps the format independent of its consumer.

### Remaining limitations

No claim about real source fetching is made by this example.

### Learn Back candidate

None.

### Provenance

Fictional example; no model execution or usage metric.
