"""Prove routing preserves the owner's golden table and candidate selection rules."""

import copy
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
                    ("independent-critique", "agy-claude", "deep", None, "human"),
                    ("docs-only", "agy", None, None, None),
                    ("large-refactor", "agy-orchestrator", "deep", None, None),
                    ("second-opinion", "agy", "deep", None, None),
                    (None, "codex", None, "medium", None)]

    def assertTable(self, view, rows):
        # Each table owns its expected rows; models come only from the adapters.
        self.assertEqual([rule["id"] for rule in view["rules"]],
                         [row[0] for row in rows if row[0] is not None])
        for rule, harness, own_capability, effort, approval in rows:
            for floor in CAPABILITIES:
                capability = own_capability or floor
                for requires in ([], ["browser"]):
                    with self.subTest(schema=view["schema"], rule=rule, floor=floor, requires=requires):
                        actual = resolve(view, rule, floor, requires, self.adapters)
                        if requires:
                            self.assertEqual(actual.get("status"), "HOLD")
                            self.assertEqual(len(actual["reasons"]), 1)
                            self.assertIn("browser", actual["reasons"][0])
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


if __name__ == "__main__":
    unittest.main()
