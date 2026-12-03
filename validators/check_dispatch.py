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

import radiant_yaml
from routing_resolution import fold
from adapter_facts import discover_adapters, load_adapters
from dispatch_formats import extract_units_block, load_requirements, validate_routing, validate_units


ROOT = Path(__file__).resolve().parents[1]


def read_text(source):
    return sys.stdin.read() if source == "-" else Path(source).read_text(encoding="utf-8")


def default_routing():
    base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return str(Path(base) / "radiant" / "routing.json")


def check_units(source):
    block = extract_units_block(read_text(source))
    if block is None:
        raise ValueError("contract without a radiant-units block")
    data = radiant_yaml.load(block)
    registry = json.loads((ROOT / "skills/radiant-delegation/agents.json").read_text(encoding="utf-8"))
    agents = {agent.get("name"): agent.get("capability") for agent in registry.get("agents", [])}
    requirements = load_requirements(ROOT / "skills/radiant-delegation/requirements.json")
    return data, validate_units(data, agents, requirements)


def check_routing(source):
    data = json.loads(read_text(source))
    if isinstance(data, dict) and data.get("schema") == 2:
        requirements = load_requirements(ROOT / "skills/radiant-delegation/requirements.json")
        adapters = load_adapters(ROOT, requirements)
    else:
        adapters = discover_adapters(ROOT)
    errors = validate_routing(data, adapters)
    return (fold(data) if not errors and data["schema"] == 2 else data), errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    units = commands.add_parser("units", help="validate a contract's radiant-units block")
    units.add_argument("contract", help="contract path, or - to read from standard input")
    routing = commands.add_parser("routing", help="validate the user's routing rules")
    routing.add_argument("rules", nargs="?", default=None,
                         help="routing.json path; defaults to $XDG_CONFIG_HOME/radiant/routing.json")
    args = parser.parse_args()
    try:
        if args.command == "units":
            data, errors = check_units(args.contract)
        else:
            data, errors = check_routing(args.rules or default_routing())
    except (OSError, ValueError) as error:
        data, errors = None, [str(error)]
    if errors:
        print(json.dumps({"errors": errors}, ensure_ascii=False))
        return 1
    print(json.dumps(data, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
