#!/usr/bin/env python3
"""Validate repository navigation, delegation consistency and portable source files."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from record_formats import extract_report_block, validate_report, validate_verdict
from validator_output import Findings, finding, result, render_json

import radiant_yaml
from adapter_facts import adapter_directories, load_adapters
from task_contracts import unfenced, validate_contract, version_field
from practice_cards import (PRACTICE_ID, baseline_ids, index_ids, practice_ids,
                            validate_card, validate_sections)
from dispatch_formats import (CAPABILITIES, extract_units_block, load_requirements,
                              validate_routing, validate_units)


ROOT = Path(__file__).resolve().parents[1]


def prose(text):
    """Ignore fenced examples and frontmatter, not actual document navigation."""
    if text.startswith("---\n"):
        text = text.split("---\n", 2)[-1]
    return re.sub(r"(?ms)^```[^\n]*\n.*?^```[^\n]*$", "", text)


def anchors(text):
    result = set()
    counts = {}
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", prose(text)):
        slug = re.sub(r"[^\w\-\s]", "", heading.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(f"{slug}-{count}" if count else slug)
    return result


def markdown_documents():
    """List tracked and untracked Markdown, honoring Git ignores such as harness worktrees."""
    if not any((directory / ".git").exists() for directory in (ROOT, *ROOT.parents)):
        return [path for path in ROOT.rglob("*.md")
                if not {".local", "__pycache__"}.intersection(path.relative_to(ROOT).parts)]
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md"],
        cwd=ROOT, capture_output=True, text=True)
    if listing.returncode != 0:
        raise ValueError(f"git ls-files failed: {listing.stderr.strip()}")
    return sorted({ROOT / relative for relative in listing.stdout.split("\0")
                   if relative and (ROOT / relative).is_file()})


def check_delegation(errors):
    """Keep delegable profiles and every adapter's model map consistent with the core."""
    registry = "skills/radiant-delegation/agents.json"
    data = json.loads((ROOT / registry).read_text(encoding="utf-8"))
    if data.get("capabilities") != CAPABILITIES:
        errors.at(registry).append(f"{registry}: capabilities must be exactly {CAPABILITIES}")
    roles = anchors((ROOT / "skills/radiant-delegation/SKILL.md").read_text(encoding="utf-8"))
    names = set()
    for agent in data.get("agents", []):
        name = agent.get("name", "")
        if not name.startswith("radiant-") or name in names:
            errors.at(registry).append(f"{registry}: invalid or repeated agent name: {name!r}")
        names.add(name)
        if agent.get("capability") not in CAPABILITIES:
            errors.at(registry).append(f"{registry}: {name}: unknown capability {agent.get('capability')!r}")
        if agent.get("access") not in ("read", "write"):
            errors.at(registry).append(f"{registry}: {name}: unknown access {agent.get('access')!r}")
        if agent.get("role") not in roles:
            errors.at(registry).append(f"{registry}: {name}: role without a section in the skill: {agent.get('role')!r}")
    bootstrap = (ROOT / "adapters/global.template.md").read_text(encoding="utf-8")
    for adapter in adapter_directories(ROOT):
        if f"adapters/{adapter.name}/README.md" not in bootstrap:
            errors.at("adapters/global.template.md").append(f"adapters/global.template.md: does not point to adapters/{adapter.name}/README.md")


def check_dispatch(errors):
    """Keep requirements, provides, the template units example and the routing example consistent."""
    example = "docs/routing.example.json"
    requirements = load_requirements(ROOT / "skills/radiant-delegation/requirements.json")
    adapter_errors = []
    adapters = load_adapters(ROOT, requirements, adapter_errors)
    errors.extend(adapter_errors)
    try:
        routing = json.loads((ROOT / example).read_text(encoding="utf-8"))
        errors.at(example).extend(f"{example}: {message}" for message in validate_routing(routing, adapters))
    except ValueError as error:
        errors.at(example).append(f"{example}: invalid JSON: {error}")
    template = "templates/task-contract.md"
    try:
        block = extract_units_block((ROOT / template).read_text(encoding="utf-8"))
        if block is None:
            raise ValueError("no radiant-units example")
        units = radiant_yaml.load(block)
    except ValueError as error:
        errors.at(template).append(f"{template}: {error}")
        return
    registry = json.loads((ROOT / "skills/radiant-delegation/agents.json").read_text(encoding="utf-8"))
    agents = {agent.get("name"): agent.get("capability") for agent in registry.get("agents", [])}
    errors.at(template).extend(f"{template}: {message}" for message in validate_units(units, agents, requirements))


def check_practices(errors):
    """Validate the catalog and its shared forms, not consumer contracts."""
    baseline = baseline_ids((ROOT / "engineering/engineering-baseline.md").read_text(encoding="utf-8"))
    cards = sorted(path for path in (ROOT / "engineering/practices").glob("*.md")
                   if path.name != "README.md")
    stems = {path.stem for path in cards}
    for path in cards:
        relative = path.relative_to(ROOT).as_posix()
        errors.at(relative).extend(f"{relative}: {message}" for message in
                      validate_card(path.read_text(encoding="utf-8"), path.stem, baseline))
    index = "engineering/practices/README.md"
    ids, messages = index_ids((ROOT / index).read_text(encoding="utf-8"))
    errors.at(index).extend(f"{index}: {message}" for message in messages)
    seen = set()
    for ident in ids:
        if ident in seen:
            errors.at(index).append(f"{index}: repeated practice id: {ident}")
        seen.add(ident)
    for ident in sorted(stems - set(ids)):
        errors.at(index).append(f"{index}: card is not indexed: {ident}")
    for ident in sorted(set(ids) - stems):
        errors.at(index).append(f"{index}: indexed card is missing: {ident}")
    form = "templates/practice-card.md"
    errors.at(form).extend(f"{form}: {message}" for message in
                  validate_sections((ROOT / form).read_text(encoding="utf-8")))
    contract = "templates/task-contract.md"
    examples = practice_ids((ROOT / contract).read_text(encoding="utf-8"))
    if not examples:
        errors.at(contract).append(f"{contract}: Practices example must name at least one practice")
    for ident in examples:
        if not PRACTICE_ID.fullmatch(ident):
            errors.at(contract).append(f"{contract}: invalid practice id: {ident}")
        elif ident not in stems:
            errors.at(contract).append(f"{contract}: unknown practice id: {ident}")


def check_contracts(errors):
    """Apply the opt-in contract rules to Radiant's own contract instances."""
    baseline = baseline_ids((ROOT / "engineering/engineering-baseline.md").read_text(encoding="utf-8"))
    catalog = {path.stem for path in (ROOT / "engineering/practices").glob("*.md")
               if path.name != "README.md"}
    latest = version_field(unfenced((ROOT / "templates/task-contract.md").read_text(encoding="utf-8")), "Version")
    for path in sorted((ROOT / "docs/plans").glob("TC-[0-9][0-9][0-9][0-9]-*.md")):
        _, messages = validate_contract(path.read_text(encoding="utf-8"), baseline, catalog, latest)
        relative = path.relative_to(ROOT).as_posix()
        errors.at(relative).extend(f"{relative}: {message}" for message in messages)


def check_records(errors):
    """Validate the published examples without requiring records in consumers."""
    registry = json.loads((ROOT / "skills/radiant-delegation/agents.json").read_text(encoding="utf-8"))
    profiles = {agent.get("name") for agent in registry.get("agents", [])}
    for relative in ("docs/verdict.example.json", "docs/report.example.md"):
        try:
            body = (ROOT / relative).read_text(encoding="utf-8")
            if relative.endswith(".json"):
                messages = validate_verdict(json.loads(body), profiles)
            else:
                block = extract_report_block(body)
                if block is None:
                    raise ValueError("report without a radiant-report block")
                messages = validate_report(radiant_yaml.load(block))
        except (OSError, ValueError) as error:
            messages = [str(error)]
        errors.at(relative).extend(f"{relative}: {message}" for message in messages)


def check(json_mode=False):
    findings = []
    for name, check_family in (("delegation", check_delegation), ("dispatch", check_dispatch),
                               ("practices", check_practices), ("contracts", check_contracts),
                               ("records", check_records)):
        check_family(Findings(findings, "repository." + name))
    link_count = 0
    documents = markdown_documents()
    for source in documents:
        relative = source.relative_to(ROOT).as_posix()
        body = prose(source.read_text(encoding="utf-8"))
        if re.search(r"/(?:Users|home)/[^\s/]+/", body):
            Findings(findings, "repository.portability", relative).append(f"personal path in portable source: {relative}")
        for raw in re.findall(r"\[[^\]]*\]\(([^)]+)\)", body):
            target = urlsplit(raw.strip("<>"))
            if target.scheme or target.netloc:
                continue
            link_count += 1
            destination = (source.parent / unquote(target.path)).resolve() if target.path else source
            if not destination.is_relative_to(ROOT):
                Findings(findings, "repository.links", relative).append(f"link outside the repository: {relative}: {raw}")
            elif not destination.exists():
                Findings(findings, "repository.links", relative).append(f"broken link: {relative}: {raw}")
            elif target.fragment and destination.is_file() and destination.suffix == ".md":
                if unquote(target.fragment) not in anchors(destination.read_text(encoding="utf-8")):
                    Findings(findings, "repository.links", relative).append(f"missing anchor: {relative}: {raw}")
    constitutions = [p for p in documents
                     if re.search(r"(?m)^# Radiant Constitution\s*$", p.read_text(encoding="utf-8"))]
    if constitutions != [ROOT / "constitution/CONSTITUTION.md"]:
        Findings(findings, "repository.constitution").append("the Constitution must have a single normative body")
    output = result("check_repository.py", None, findings,
                    {"documents": len(documents), "links": link_count})
    return emit(output, json_mode)


def emit(output, json_mode):
    if json_mode:
        print(render_json(output), end="")
    elif output["findings"]:
        prefix = "FAIL: " if output["findings"][0]["id"] == "repository.aborted" else "FAIL:\n"
        print(prefix + "\n".join(item["message"] for item in output["findings"]), file=sys.stderr)
    else:
        data = output["data"]
        print(f"PASS: {data['documents']} documents; {data['links']} local links.")
    return 0 if output["status"] == "PASS" else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print a validator result")
    args = parser.parse_args()
    try:
        return check(args.json)
    except (OSError, ValueError, KeyError) as error:
        return emit(result("check_repository.py", None,
                           [finding("repository.aborted", str(error))]), args.json)


if __name__ == "__main__":
    sys.exit(main())
