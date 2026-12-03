#!/usr/bin/env python3
"""Validate one Task Contract, with an optional explicit Engineering Profile.

Read-only. Success prints template_version and practices as JSON and exits 0;
invalid or unreadable input prints {"errors": [...]} and exits 1. Usage exits 2.
"""

import argparse
import json
from pathlib import Path
import sys

from validator_output import finding, result, render_json

from practice_cards import baseline_ids
from task_contracts import unfenced, validate_contract, version_field

ROOT = Path(__file__).resolve().parents[1]


def read_text(source):
    try:
        return sys.stdin.read() if source == '-' else Path(source).read_text(encoding='utf-8')
    except (OSError, UnicodeError) as error:
        raise ValueError(f'{source}: {error}') from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('contract', help='contract path, or - for standard input')
    parser.add_argument('--profile', help='explicit Engineering Profile path')
    parser.add_argument("--json", action="store_true", help="print a validator result")
    args = parser.parse_args()
    source = args.contract
    try:
        text = read_text(args.contract)
        source = args.profile
        profile = read_text(args.profile) if args.profile is not None else None
        source = None
        baseline = baseline_ids(read_text(ROOT / 'engineering/engineering-baseline.md'))
        catalog = {path.stem for path in (ROOT / 'engineering/practices').glob('*.md')
                   if path.name != 'README.md'}
        latest = version_field(unfenced(read_text(ROOT / 'templates/task-contract.md')), 'Version')
        data, errors = validate_contract(text, baseline, catalog, latest, profile)
        findings = [finding("contract.content", message, args.contract) for message in errors]
    except (OSError, ValueError) as error:
        data, findings = None, [finding("contract.input", str(error), source)]
    output = result("check_contract.py", None, findings, data)
    if args.json:
        print(render_json(output), end="")
    else:
        print(json.dumps({'errors': [item['message'] for item in findings]} if findings else data,
                         ensure_ascii=False))
    return 0 if output["status"] == "PASS" else 1


if __name__ == '__main__':
    sys.exit(main())
