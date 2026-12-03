#!/usr/bin/env python3
"""Validate a contract's execution units or the user's routing rules for a dispatch operator.

Read-only. Success prints JSON and exits 0: parsed units or schema 1 routing,
or schema 2 routing folded into rules/use/default for the operator. Invalid
content prints {"errors": [...]} and exits 1; a usage error exits 2.
"""

import argparse
import json
import os
from pathlib import Path
import sys

from record_formats import extract_report_block, validate_report, validate_verdict
from validator_output import finding, result, render_json

import radiant_yaml
from routing_resolution import fold
from adapter_facts import discover_adapters, load_adapters
from dispatch_formats import extract_units_block, load_requirements, routing_findings, validate_units


ROOT = Path(__file__).resolve().parents[1]


class InputFailure(ValueError):
    def __init__(self, error, source):
        super().__init__(str(error))
        self.source = source
        self.line = error.lineno if isinstance(error, json.JSONDecodeError) else None


def read_text(source):
    try:
        return sys.stdin.read() if source == "-" else Path(source).read_text(encoding="utf-8")
    except (OSError, ValueError) as error:
        raise InputFailure(error, source) from error


def read_json(source):
    try:
        return json.loads(read_text(source))
    except json.JSONDecodeError as error:
        raise InputFailure(error, source) from error


def default_routing():
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return str(Path(base) / "radiant" / "routing.json")


def check_units(source):
    text = read_text(source)
    try:
        block = extract_units_block(text)
        if block is None:
            raise ValueError("contract without a radiant-units block")
        data = radiant_yaml.load(block)
    except ValueError as error:
        return None, [str(error)]
    registry = json.loads((ROOT / "skills/radiant-delegation/agents.json").read_text(encoding="utf-8"))
    agents = {agent.get("name"): agent.get("capability") for agent in registry.get("agents", [])}
    requirements = load_requirements(ROOT / "skills/radiant-delegation/requirements.json")
    return data, validate_units(data, agents, requirements)


def check_routing(source):
    data = read_json(source)
    if isinstance(data, dict) and data.get("schema") == 2:
        requirements = load_requirements(ROOT / "skills/radiant-delegation/requirements.json")
        adapters = load_adapters(ROOT, requirements)
    else:
        adapters = discover_adapters(ROOT)
    errors = routing_findings(data, adapters)
    return (fold(data) if not errors and data["schema"] == 2 else data), errors


def check_verdict(source):
    data = read_json(source)
    registry = json.loads((ROOT / "skills/radiant-delegation/agents.json").read_text(encoding="utf-8"))
    profiles = {agent.get("name") for agent in registry.get("agents", [])}
    return data, validate_verdict(data, profiles)


def check_report(source):
    text = read_text(source)
    try:
        block = extract_report_block(text)
        if block is None:
            raise ValueError("report without a radiant-report block")
        data = radiant_yaml.load(block)
    except ValueError as error:
        return None, [str(error)]
    return data, validate_report(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print a validator result")
    commands = parser.add_subparsers(dest="command", required=True)
    units = commands.add_parser("units", help="validate a contract's radiant-units block")
    units.add_argument("contract", help="contract path, or - to read from standard input")
    routing = commands.add_parser("routing", help="validate the user's routing rules")
    routing.add_argument("rules", nargs="?", default=None,
                         help="routing.json path; defaults to $XDG_CONFIG_HOME/radiant/routing.json")
    verdict = commands.add_parser("verdict", help="validate a verdict document")
    verdict.add_argument("source", help="verdict path, or - for standard input")
    report = commands.add_parser("report", help="validate a unit report block")
    report.add_argument("source", help="report path, or - for standard input")
    for subparser in (units, routing, verdict, report):
        subparser.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
                               help="print a validator result")
    args = parser.parse_args()
    if args.command == "units":
        source = args.contract
    elif args.command == "routing":
        source = args.rules or default_routing()
    else:
        source = args.source
    try:
        if args.command == "units":
            data, errors = check_units(source)
            findings = [finding("dispatch.units", message, source) for message in errors]
        elif args.command == "routing":
            data, errors = check_routing(source)
            findings = [finding("dispatch.routing.harness-without-adapter" if kind == "harness-without-adapter" else "dispatch.routing", message, source) for kind, message in errors]
        else:
            check = check_verdict if args.command == "verdict" else check_report
            data, errors = check(source)
            findings = [finding("dispatch." + args.command, message, source) for message in errors]
    except InputFailure as error:
        data, findings = None, [finding("dispatch.input", str(error), error.source, error.line)]
    except (OSError, ValueError) as error:
        data, findings = None, [finding("dispatch.input", str(error))]
    output = result("check_dispatch.py", args.command, findings, data)
    if args.json:
        print(render_json(output), end="")
    else:
        print(json.dumps({"errors": [item["message"] for item in findings]} if findings else data,
                         ensure_ascii=False))
    return 0 if output["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
