"""Fold validated routing policy and resolve a folded view against adapter facts.

This reference library has no command or backend launch mechanics. Callers
validate before folding; schema 1 and folded schema 2 share the same resolver.
"""

from copy import deepcopy

from dispatch_formats import CAPABILITIES


def fold(data):
    """Keep schema 1 unchanged; expose schema 2 in the consumer's rules/use shape."""
    if data["schema"] == 1:
        return deepcopy(data)
    rules = []
    for policy in data["policy"]["rules"]:
        candidates = deepcopy(data["resolution"][policy["resolve"]])
        for candidate in candidates:
            if "capability" not in candidate and "capability" in policy:
                candidate["capability"] = policy["capability"]
        rule = {"id": policy["id"], "when": policy["when"], "use": candidates}
        for key in ("approval", "why", "independent"):
            if key in policy:
                rule[key] = policy[key]
        rules.append(rule)
    return {"schema": data["schema"], "rules": rules,
            "default": deepcopy(data["resolution"][data["policy"]["default"]])}


def resolve(view, rule_id, floor, requires, adapters, authors=()):
    """Return the first viable selection or HOLD with one reason per candidate.

    Missing effort and approval are None. A schema 1 effort the adapter does
    not accept is None with omitted_reason, mirroring the consumer's prepare.
    Independent rules require known author adapters and skip vendors equal to
    any author's. Non-independent rules and the default ignore authors.
    """
    if floor not in CAPABILITIES:
        raise ValueError(f"unknown capability floor {floor!r}")
    approval = None
    independent = False
    if rule_id is None:
        candidates = view["default"]
    else:
        rule = next((rule for rule in view["rules"] if rule["id"] == rule_id), None)
        if rule is None:
            raise ValueError(f"unknown rule {rule_id!r}")
        candidates = rule["use"]
        approval = rule.get("approval")
        independent = rule.get("independent", False)
    if independent:
        authors = () if authors is None else tuple(authors)
        if not authors:
            raise ValueError(f"rule '{rule_id}' is independent and requires authors")
        for author in authors:
            if author not in adapters:
                raise ValueError(f"rule '{rule_id}': author '{author}' has no adapter")
    reasons = []
    for candidate in candidates:
        harness = candidate["harness"]
        adapter = adapters.get(harness)
        if adapter is None:
            reasons.append(f"{harness}: harness without an adapter")
            continue
        missing = [term for term in requires if term not in adapter["provides"]]
        if missing:
            reasons.append(f"{harness}: provides.json does not cover {', '.join(missing)}")
            continue
        if independent:
            matching_author = next((author for author in authors
                                    if adapter["vendor"] == adapters[author]["vendor"]), None)
            if matching_author is not None:
                reasons.append(f"{harness}: same vendor as author {matching_author} "
                               f"in independent rule {rule_id}")
                continue
        capability = candidate.get("capability", floor)
        if capability not in CAPABILITIES or CAPABILITIES.index(capability) > CAPABILITIES.index(floor):
            reasons.append(f"{harness}: capability {capability} below floor {floor}")
            continue
        model = adapter["models"].get(capability)
        if model is None:
            reasons.append(f"{harness}: capabilities.json has no model for {capability}")
            continue
        effort = candidate.get("effort")
        result = {"harness": harness, "capability": capability, "model": model,
                  "effort": effort, "approval": approval}
        if effort is not None and effort not in adapter["efforts"]:
            result["effort"] = None
            result["omitted_reason"] = f"{harness}: effort {effort!r} not listed in adapter efforts"
        return result
    return {"status": "HOLD", "reasons": reasons}
