"""Prove routing preserves the owner's golden table and candidate selection rules."""

import copy
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "validators"))

from adapter_facts import load_adapters  # noqa: E402
from dispatch_formats import CAPABILITIES, load_requirements  # noqa: E402
from routing_resolution import fold, resolve  # noqa: E402

BASELINE = SOURCE / "tests/fixtures/routing-schema1.json"
EXAMPLE = SOURCE / "docs/routing.example.json"


class RoutingFixture(unittest.TestCase):
    def setUp(self):
        self.adapters = load_adapters(SOURCE, load_requirements(
            SOURCE / "skills/radiant-delegation/requirements.json"))

    baseline_rows = [("build", "codex", None, "medium", None),
                     ("bug-fix", "codex", None, "high", None),
                     ("frontend", "claude-code", "deep", "medium", None),
                     ("plans-and-contracts", "claude-code", "deep", "high", None),
                     ("independent-critique", "claude-code", "deep", "high", "human"),
                     (None, "codex", None, "medium", None)]
    example_rows = [("build", "codex", None, "medium", None),
                    ("bug-fix", "codex", None, "high", None),
                    ("frontend", "claude-code", "deep", "medium", None),
                    ("plans-and-contracts", "claude-code", "deep", "high", None),
                    ("independent-critique", "agy-claude", "deep", None, "human", ("codex",)),
                    ("docs-only", "agy", None, None, None),
                    ("large-refactor", "agy-orchestrator", "deep", None, None),
                    ("second-opinion", "agy", "deep", None, None),
                    ("plan-second-opinion", "agy", "deep", None, None, ("claude-code",)),
                    (None, "codex", None, "medium", None)]

    def assertTable(self, view, rows):
        # Each table owns its expected rows; models come only from the adapters.
        self.assertEqual([rule["id"] for rule in view["rules"]],
                         [row[0] for row in rows if row[0] is not None])
        for row in rows:
            rule, harness, own_capability, effort, approval = row[:5]
            authors = row[5] if len(row) > 5 else ()
            for floor in CAPABILITIES:
                capability = own_capability or floor
                for requires in ([], ["browser"]):
                    with self.subTest(schema=view["schema"], rule=rule, floor=floor, requires=requires):
                        kwargs = {"authors": authors} if len(row) > 5 else {}
                        actual = resolve(view, rule, floor, requires, self.adapters, **kwargs)
                        if requires:
                            self.assertEqual(actual.get("status"), "HOLD")
                            candidates = (view["default"] if rule is None else
                                          next(r["use"] for r in view["rules"] if r["id"] == rule))
                            self.assertEqual(len(actual["reasons"]), len(candidates))
                            self.assertTrue(all("browser" in reason for reason in actual["reasons"]))
                        else:
                            self.assertEqual(actual, {"harness": harness, "capability": capability,
                                "model": self.adapters[harness]["models"][capability],
                                "effort": effort, "approval": approval})


class GoldenTableTests(RoutingFixture):
    def test_schema1_golden_table(self):
        self.assertTable(json.loads(BASELINE.read_text(encoding="utf-8")), self.baseline_rows)

    def test_schema2_golden_table(self):
        data = json.loads(EXAMPLE.read_text())
        self.assertEqual(data["schema"], 2)
        self.assertTable(fold(data), self.example_rows)

    def command_view(self, path):
        result = subprocess.run([sys.executable, str(SOURCE / "validators/check_dispatch.py"),
                                 "routing", str(path)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def test_schema1_command_golden_table(self):
        self.assertTable(self.command_view(BASELINE), self.baseline_rows)

    def test_schema2_command_golden_table(self):
        view = self.command_view(EXAMPLE)
        self.assertEqual(view["schema"], 2)
        self.assertTable(view, self.example_rows)

    def test_fold_matches_baseline_except_schema_and_why(self):
        baseline = json.loads(BASELINE.read_text())
        actual = fold(json.loads(EXAMPLE.read_text()))
        preserved = {rule["id"] for rule in baseline["rules"]} - {"independent-critique"}
        for view in (baseline, actual):
            del view["schema"]
            view["rules"] = [rule for rule in view["rules"] if rule["id"] in preserved]
            for rule in view["rules"]:
                rule.pop("why", None)
        self.assertEqual(actual, baseline)

    def test_schema2_example_does_not_copy_adapter_model_ids(self):
        example = EXAMPLE.read_text()
        for facts in self.adapters.values():
            for model in facts["models"].values():
                self.assertNotIn(model, example)


class ResolutionTests(RoutingFixture):
    def view(self, candidates):
        return {"schema": 1, "rules": [], "default": candidates}

    def test_fold_inherits_rule_capability_and_preserves_candidate_override(self):
        data = {"schema": 2, "policy": {"rules": [
            {"id": "build", "when": "Build", "resolve": "work", "capability": "standard",
             "approval": "human", "why": "Owner preference"}], "default": "work"},
            "resolution": {"work": [{"harness": "codex"}, {"harness": "claude-code", "capability": "deep"}]}}
        before = copy.deepcopy(data)
        actual = fold(data)
        self.assertEqual(actual, {"schema": 2, "rules": [{"id": "build", "when": "Build",
            "use": [{"harness": "codex", "capability": "standard"},
                    {"harness": "claude-code", "capability": "deep"}],
            "approval": "human", "why": "Owner preference"}], "default": data["resolution"]["work"]})
        actual["default"][0]["harness"] = "changed"
        self.assertEqual(data, before)

    def test_fold_schema1_preserves_all_fields(self):
        data = json.loads(BASELINE.read_text())
        self.assertEqual(fold(data), data)

    def test_fallback_skips_missing_adapter(self):
        view = self.view([{"harness": "missing"}, {"harness": "codex"}])
        self.assertEqual(resolve(view, None, "standard", [], self.adapters).get("harness"), "codex")

    def test_fallback_skips_capability_below_floor(self):
        view = self.view([{"harness": "claude-code", "capability": "light"}, {"harness": "codex"}])
        self.assertEqual(resolve(view, None, "deep", [], self.adapters).get("harness"), "codex")

    def test_all_candidates_below_floor_hold_with_each_reason(self):
        view = self.view([{"harness": "codex", "capability": "light"},
                          {"harness": "claude-code", "capability": "standard"}])
        actual = resolve(view, None, "deep", [], self.adapters)
        self.assertEqual(actual.get("status"), "HOLD")
        self.assertEqual(len(actual["reasons"]), 2)
        self.assertTrue(all("below" in reason and "deep" in reason for reason in actual["reasons"]))

    def test_fallback_skips_missing_provides(self):
        adapters = copy.deepcopy(self.adapters)
        adapters["codex"]["provides"] = ["browser"]
        view = self.view([{"harness": "claude-code"}, {"harness": "codex"}])
        self.assertEqual(resolve(view, None, "standard", ["browser"], adapters).get("harness"), "codex")

    def test_hold_reports_missing_adapter(self):
        actual = resolve(self.view([{"harness": "missing"}]), None, "standard", [], self.adapters)
        self.assertEqual(actual.get("status"), "HOLD")
        self.assertEqual(len(actual["reasons"]), 1)
        self.assertIn("missing", actual["reasons"][0])

    def test_omitted_effort_is_none_without_an_omission_reason(self):
        actual = resolve(self.view([{"harness": "codex"}]), None, "standard", [], self.adapters)
        self.assertIn("effort", actual)
        self.assertIsNone(actual["effort"])
        self.assertNotIn("omitted_reason", actual)

    def test_schema1_unaccepted_effort_is_omitted_with_reason(self):
        view = self.view([{"harness": "codex", "effort": "not-accepted"}])
        actual = resolve(view, None, "standard", [], self.adapters)
        self.assertIsNone(actual["effort"])
        self.assertIn("not-accepted", actual["omitted_reason"])
        self.assertIn("codex", actual["omitted_reason"])

    def test_unknown_rule_is_an_error_not_default(self):
        view = json.loads(BASELINE.read_text())
        with self.assertRaisesRegex(ValueError, "unknown rule"):
            resolve(view, "missing-rule", "standard", [], self.adapters)

    def test_unknown_floor_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "floor"):
            resolve(self.view([{"harness": "codex"}]), None, "unknown", [], self.adapters)


class IndependentResolutionTests(RoutingFixture):
    def independent_view(self, harnesses=("claude-code", "agy")):
        return {"schema": 2, "rules": [{"id": "critic", "when": "Critique",
            "independent": True, "use": [{"harness": h} for h in harnesses]}],
            "default": [{"harness": "codex"}]}

    def test_fold_carries_independent(self):
        data = {"schema": 2, "policy": {"rules": [{"id": "critic", "when": "Critique",
            "independent": True, "resolve": "work"}], "default": "work"},
            "resolution": {"work": [{"harness": "codex"}]}}
        self.assertIs(fold(data)["rules"][0]["independent"], True)

    def test_same_vendor_skip_names_harness_author_and_rule(self):
        actual = resolve(self.independent_view(("claude-code",)), "critic", "deep", [],
                         self.adapters, authors=["agy-claude"])
        self.assertEqual(actual, {"status": "HOLD", "reasons": [
            "claude-code: same vendor as author agy-claude in independent rule critic"]})

    def test_single_pass_authors_preserve_skip_and_empty_refusal(self):
        view = self.independent_view(("agy-claude",))
        with self.subTest(authors="nonempty generator"):
            actual = resolve(view, "critic", "deep", [], self.adapters,
                             authors=(author for author in ["claude-code"]))
            self.assertEqual(actual, {"status": "HOLD", "reasons": [
                "agy-claude: same vendor as author claude-code in independent rule critic"]})
        with self.subTest(authors="empty generator"):
            with self.assertRaises(ValueError) as caught:
                resolve(view, "critic", "deep", [], self.adapters,
                        authors=(author for author in []))
            self.assertEqual(str(caught.exception), "rule 'critic' is independent and requires authors")

    def test_mixed_authors_skip_every_candidate(self):
        actual = resolve(self.independent_view(), "critic", "deep", [], self.adapters,
                         authors=["codex", "agy-claude", "agy-orchestrator"])
        self.assertEqual(actual, {"status": "HOLD", "reasons": [
            "claude-code: same vendor as author agy-claude in independent rule critic",
            "agy: same vendor as author agy-orchestrator in independent rule critic"]})

    def test_missing_authors_refuses_with_rule(self):
        with self.assertRaises(ValueError) as caught:
            resolve(self.independent_view(), "critic", "deep", [], self.adapters)
        self.assertEqual(str(caught.exception), "rule 'critic' is independent and requires authors")

    def test_unknown_author_refuses_with_rule_and_author(self):
        with self.assertRaises(ValueError) as caught:
            resolve(self.independent_view(), "critic", "deep", [], self.adapters,
                    authors=["codex", "missing"])
        self.assertEqual(str(caught.exception), "rule 'critic': author 'missing' has no adapter")

    def test_non_independent_ignores_authors(self):
        view = self.independent_view()
        del view["rules"][0]["independent"]
        self.assertEqual(resolve(view, "critic", "deep", [], self.adapters,
                                 authors=["claude-code", "missing"]),
                         resolve(view, "critic", "deep", [], self.adapters))

    def test_default_ignores_same_vendor_and_unknown_authors(self):
        view = self.independent_view()
        for floor in CAPABILITIES:
            for authors in (["codex"], ["codex", "missing"]):
                self.assertEqual(resolve(view, None, floor, [], self.adapters, authors=authors),
                                 resolve(view, None, floor, [], self.adapters))

    def test_vendor_equality_is_opaque(self):
        for token in ("Acme", "acme ", "acme-labs", "ac"):
            with self.subTest(token=token):
                facts = {"provides": [], "efforts": [], "models": {"deep": "fixture"}}
                adapters = {"author": dict(facts, vendor="acme"),
                            "same": dict(facts, vendor="acme"), "other": dict(facts, vendor=token)}
                actual = resolve(self.independent_view(("same", "other")), "critic", "deep", [],
                                 adapters, authors=["author"])
                self.assertEqual(actual, {"harness": "other", "capability": "deep", "model": "fixture",
                                          "effort": None, "approval": None})


class IndependentExampleTests(RoutingFixture):
    command_view = GoldenTableTests.command_view

    def test_independent_golden_rows(self):
        rows = [
            ("independent-critique", ("codex",), "agy-claude"),
            ("independent-critique", ("claude-code",), "agy"),
            ("independent-critique", ("agy-claude",), "agy"),
            ("independent-critique", ("agy",), "agy-claude"),
            ("independent-critique", ("agy-orchestrator",), "agy-claude"),
            ("independent-critique", ("codex", "claude-code"), "agy"),
            ("independent-critique", ("claude-code", "agy"), None),
            ("independent-critique", ("codex", "claude-code", "agy-orchestrator"), None),
            ("plan-second-opinion", ("claude-code",), "agy"),
            ("plan-second-opinion", ("codex",), "agy"),
            ("plan-second-opinion", ("agy-claude",), "agy"),
            ("plan-second-opinion", ("agy",), None),
            ("plan-second-opinion", ("agy-orchestrator",), None)]
        for view in (fold(json.loads(EXAMPLE.read_text())), self.command_view(EXAMPLE)):
            for rule, authors, harness in rows:
                for floor in CAPABILITIES:
                    with self.subTest(rule=rule, authors=authors, floor=floor):
                        actual = resolve(view, rule, floor, [], self.adapters, authors=authors)
                        if harness is None:
                            candidates = next(r["use"] for r in view["rules"] if r["id"] == rule)
                            self.assertEqual(actual["status"], "HOLD")
                            self.assertEqual(len(actual["reasons"]), len(candidates))
                            self.assertTrue(all("same vendor as author" in r and rule in r
                                                for r in actual["reasons"]))
                        else:
                            self.assertEqual(actual, {"harness": harness, "capability": "deep",
                                "model": self.adapters[harness]["models"]["deep"], "effort": None,
                                "approval": "human" if rule == "independent-critique" else None})
            for rule in ("independent-critique", "plan-second-opinion"):
                with self.assertRaisesRegex(ValueError, "requires authors"):
                    resolve(view, rule, "deep", [], self.adapters, authors=[])

    def test_every_author_subset_in_every_order(self):
        view = fold(json.loads(EXAMPLE.read_text()))
        rules = [r for r in view["rules"] if r.get("independent")]
        self.assertEqual({r["id"] for r in rules}, {"independent-critique", "plan-second-opinion"})
        for size in range(1, len(self.adapters) + 1):
            for authors in itertools.permutations(self.adapters, size):
                vendors = {self.adapters[a]["vendor"] for a in authors}
                for rule in rules:
                    for floor in CAPABILITIES:
                        with self.subTest(rule=rule["id"], floor=floor, authors=authors):
                            actual = resolve(view, rule["id"], floor, [], self.adapters, authors=authors)
                            if actual.get("status") != "HOLD":
                                self.assertNotIn(self.adapters[actual["harness"]]["vendor"], vendors)

    def test_example_rule_texts_and_markers(self):
        data = json.loads(EXAMPLE.read_text())
        rules = {r["id"]: r for r in data["policy"]["rules"]}
        self.assertEqual({k for k, r in rules.items() if r.get("independent")},
                         {"independent-critique", "plan-second-opinion"})
        self.assertEqual(rules["independent-critique"]["when"],
                         "Critique of any model-written Build or other model-written work product")
        plan = rules["plan-second-opinion"]
        self.assertEqual((plan["when"], plan["capability"], plan["independent"], plan["resolve"]),
                         ("Second opinion on any model-written plan or Task Contract, docs-only ones included",
                          "deep", True, "wide-reading"))
        self.assertEqual(rules["second-opinion"]["when"],
                         "Large reads and second opinions on work other than plans and Task Contracts")
        self.assertEqual((rules["plans-and-contracts"]["when"], rules["plans-and-contracts"]["resolve"]),
                         ("Planning and non-docs Task Contracts", "judgment"))

    def test_non_independent_example_rules_preserved_with_authors(self):
        view = fold(json.loads(EXAMPLE.read_text()))
        for row in self.example_rows:
            rule, harness, own_capability, effort, approval = row[:5]
            if len(row) > 5:
                continue
            for floor in CAPABILITIES:
                capability = own_capability or floor
                expected = {"harness": harness, "capability": capability,
                            "model": self.adapters[harness]["models"][capability],
                            "effort": effort, "approval": approval}
                for authors in ((), (harness,), ("missing",)):
                    self.assertEqual(resolve(view, rule, floor, [], self.adapters, authors=authors), expected)


if __name__ == "__main__":
    unittest.main()
