"""Exercise the dispatch validator command that operators call with this checkout's rules."""

import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "validators"))

import radiant_yaml  # noqa: E402
from dispatch_formats import extract_units_block  # noqa: E402

COMMAND = SOURCE / "validators/check_dispatch.py"
TEMPLATE = SOURCE / "templates/task-contract.md"
ROUTING = SOURCE / "tests/fixtures/routing-schema1.json"


def run(*args, stdin=None, env=None):
    return subprocess.run([sys.executable, str(COMMAND), *args], input=stdin,
                          capture_output=True, text=True, env=env)


class UnitsCommandTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="radiant-dispatch-")
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)

    def contract(self, text):
        path = self.dir / "TC-0025-example.md"
        path.write_text(text, encoding="utf-8")
        return path

    def test_template_units_print_the_same_value_as_the_canonical_reader(self):
        # Protects operators that consume the parsed units instead of parsing YAML themselves.
        result = run("units", str(TEMPLATE))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = radiant_yaml.load(extract_units_block(TEMPLATE.read_text(encoding="utf-8")))
        self.assertEqual(json.loads(result.stdout), expected)

    def test_contract_read_from_stdin(self):
        # Operators read the contract from a Git commit, so it never exists as a file.
        result = run("units", "-", stdin=TEMPLATE.read_text(encoding="utf-8"))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(len(json.loads(result.stdout)["units"]), 2)

    def test_invalid_unit_lists_errors_and_exits_1(self):
        # A wrong role must never reach a launch.
        text = TEMPLATE.read_text(encoding="utf-8").replace("role: radiant-dev", "role: nobody", 1)
        result = run("units", str(self.contract(text)))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        errors = json.loads(result.stdout)["errors"]
        self.assertTrue(any("'nobody'" in error for error in errors), errors)

    def test_restricted_yaml_error_keeps_the_line(self):
        # The subset is the canonical one; a full YAML parser would accept this anchor.
        text = TEMPLATE.read_text(encoding="utf-8").replace("depends_on: []", "depends_on: &a []", 1)
        result = run("units", str(self.contract(text)))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("line", json.loads(result.stdout)["errors"][0])

    def test_contract_without_block_exits_1(self):
        # Without units the contract is a single package; there is nothing to dispatch.
        result = run("units", str(self.contract("# Contract\n\nNo units.\n")))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("radiant-units", json.loads(result.stdout)["errors"][0])

    def test_missing_contract_exits_1(self):
        result = run("units", str(self.dir / "absent.md"))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(json.loads(result.stdout)["errors"])

    def test_usage_error_exits_2(self):
        self.assertEqual(run("units").returncode, 2)
        self.assertEqual(run("unknown", "x").returncode, 2)


class RoutingCommandTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="radiant-routing-")
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)

    def env(self, **values):
        env = {key: value for key, value in os.environ.items() if key != "XDG_CONFIG_HOME"}
        env.update(values)
        return env

    def test_schema1_rules_pass_and_print_the_rules(self):
        result = run("routing", str(ROUTING))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout), json.loads(ROUTING.read_text(encoding="utf-8")))

    def test_default_path_follows_xdg_config_home(self):
        # The instance belongs to the user, at the path that docs/routing.md defines.
        (self.dir / "radiant").mkdir()
        (self.dir / "radiant/routing.json").write_text(ROUTING.read_text(encoding="utf-8"),
                                                       encoding="utf-8")
        result = run("routing", env=self.env(XDG_CONFIG_HOME=str(self.dir)))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_default_path_without_xdg_uses_home_config(self):
        home = self.dir / "home"
        (home / ".config/radiant").mkdir(parents=True)
        (home / ".config/radiant/routing.json").write_text(ROUTING.read_text(encoding="utf-8"),
                                                           encoding="utf-8")
        result = run("routing", env=self.env(HOME=str(home)))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_harness_without_adapter_fails(self):
        # Routing to a harness without adapter would launch a session without the Radiant bootstrap.
        data = json.loads(ROUTING.read_text(encoding="utf-8"))
        data["default"] = [{"harness": "unknown-harness"}]
        path = self.dir / "routing.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        result = run("routing", str(path))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        errors = json.loads(result.stdout)["errors"]
        self.assertTrue(any("without an adapter" in error for error in errors), errors)

    def test_directory_without_adapter_files_is_not_an_adapter(self):
        # An empty directory is invisible to Git, so the pin gate would not catch it.
        root = self.dir / "radiant"
        for directory in ("adapters", "skills", "validators"):
            shutil.copytree(SOURCE / directory, root / directory,
                            ignore=shutil.ignore_patterns("__pycache__"))
        (root / "adapters/ghost").mkdir()
        data = json.loads(ROUTING.read_text(encoding="utf-8"))
        data["default"] = [{"harness": "ghost"}]
        path = self.dir / "routing.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        result = subprocess.run([sys.executable, str(root / "validators/check_dispatch.py"), "routing",
                                 str(path)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(any("'ghost'" in error for error in json.loads(result.stdout)["errors"]))

    def test_schema1_output_preserves_why_and_exact_bytes(self):
        result = run("routing", str(ROUTING))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, json.dumps(json.loads(ROUTING.read_text()), ensure_ascii=False) + "\n")

    def test_schema1_missing_harness_fallback_keeps_exact_refusal_bytes(self):
        data = {"schema": 1, "rules": [{"id": "docs-only", "when": "Docs",
            "use": [{"harness": "missing-harness"}, {"harness": "codex"}]}], "default": [{"harness": "codex"}]}
        result = run("routing", "-", stdin=json.dumps(data))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, '{"errors": ["rule \'docs-only\': harness without an adapter \'missing-harness\'"]}\n')

    def test_schema2_prints_folded_view_and_demerzel_shape(self):
        from test_dispatch_formats import schema2_fixture
        data = schema2_fixture()
        data["policy"]["rules"][0].update(capability="deep", approval="human")
        result = run("routing", "-", stdin=json.dumps(data))
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = {"schema": 2, "rules": [{"id": "build", "when": "Build", "why": "Owner preference",
            "approval": "human", "use": [{"harness": "codex", "effort": "medium", "capability": "deep"}]}],
            "default": [{"harness": "codex", "effort": "medium"}]}
        self.assertEqual(json.loads(result.stdout), expected)
        # Mirror the fields read by Demerzel validators.ts:144-169.
        for view in (json.loads(result.stdout), json.loads(run("routing", str(ROUTING)).stdout)):
            self.assertIsInstance(view["rules"], list)
            for rule in view["rules"]:
                self.assertIsInstance(rule["id"], str)
                self.assertIsInstance(rule["use"], list)
                self.assertIn(rule.get("approval"), (None, "human"))
            candidates = view["default"] + [candidate for rule in view["rules"] for candidate in rule["use"]]
            for candidate in candidates:
                self.assertLessEqual(set(candidate), {"harness", "capability", "effort"})
                self.assertIsInstance(candidate["harness"], str)
                for field in ("capability", "effort"):
                    if field in candidate:
                        self.assertIsInstance(candidate[field], str)

    def test_schema2_missing_harness_refusal_keeps_consumer_error_phrase(self):
        from test_dispatch_formats import schema2_fixture
        data = schema2_fixture()
        data["resolution"]["implementation"][0]["harness"] = "missing-harness"
        result = run("routing", "-", stdin=json.dumps(data))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("harness without an adapter", result.stdout)
        self.assertIn("missing-harness", result.stdout)

    def test_agy_schema1_fallback_is_accepted_with_exact_output(self):
        for name in ("agy", "agy-claude", "agy-orchestrator"):
            with self.subTest(adapter=name):
                data = {"schema": 1, "rules": [{"id": "docs-only", "when": "Docs",
                    "use": [{"harness": name}, {"harness": "codex"}]}],
                    "default": [{"harness": "codex"}]}
                result = run("routing", "-", stdin=json.dumps(data))
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(result.stdout, json.dumps(data, ensure_ascii=False) + "\n")

    def test_agy_schema2_accepts_each_sibling_and_refuses_effort(self):
        for name in ("agy", "agy-claude", "agy-orchestrator"):
            with self.subTest(adapter=name):
                data = {"schema": 2, "policy": {"rules": [
                    {"id": "docs", "when": "Docs", "resolve": "documentation"}],
                    "default": "documentation"},
                    "resolution": {"documentation": [{"harness": name}]}}
                result = run("routing", "-", stdin=json.dumps(data))
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(json.loads(result.stdout)["rules"][0]["use"], [{"harness": name}])
                data["resolution"]["documentation"][0]["effort"] = "high"
                result = run("routing", "-", stdin=json.dumps(data))
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                for phrase in ("not listed in adapter efforts", "documentation", name, "high"):
                    self.assertIn(phrase, result.stdout)

    def test_codex_minimal_effort_never_reaches_a_launch(self):
        # Fails if provides.json lists `minimal` again: Codex CLI 0.175.0
        # refuses it for every mapped model (#101). Schema 2 refuses the rule;
        # schema 1 keeps its protocol and drops the effort at resolution.
        from adapter_facts import load_adapters
        from dispatch_formats import load_requirements
        from routing_resolution import resolve
        from test_dispatch_formats import schema2_fixture
        schema2 = schema2_fixture()
        schema2["resolution"]["implementation"][0].update(harness="codex", effort="minimal")
        result = run("routing", "-", stdin=json.dumps(schema2))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for phrase in ("not listed in adapter efforts", "codex", "minimal"):
            self.assertIn(phrase, result.stdout)
        schema1 = {"schema": 1, "rules": [], "default": [{"harness": "codex", "effort": "minimal"}]}
        result = run("routing", "-", stdin=json.dumps(schema1))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        adapters = load_adapters(SOURCE, load_requirements(
            SOURCE / "skills/radiant-delegation/requirements.json"))
        actual = resolve(json.loads(result.stdout), None, "deep", [], adapters)
        self.assertIsNone(actual["effort"])
        self.assertIn("minimal", actual["omitted_reason"])

    def test_codex_max_effort_is_accepted(self):
        # Fails if provides.json drops `max`, which Codex CLI 0.175.0 lists as
        # supported for every mapped model and the owner chose to offer (#101).
        from test_dispatch_formats import schema2_fixture
        data = schema2_fixture()
        data["resolution"]["implementation"][0].update(harness="codex", effort="max")
        result = run("routing", "-", stdin=json.dumps(data))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["rules"][0]["use"], [{"harness": "codex", "effort": "max"}])

    def test_agy_resolves_full_model_at_each_floor_and_omits_schema1_effort(self):
        from adapter_facts import load_adapters
        from dispatch_formats import load_requirements
        from routing_resolution import resolve
        adapters = load_adapters(SOURCE, load_requirements(
            SOURCE / "skills/radiant-delegation/requirements.json"))
        for name in ("agy", "agy-claude", "agy-orchestrator"):
            for floor in ("deep", "standard", "light"):
                with self.subTest(adapter=name, floor=floor):
                    data = {"schema": 1, "rules": [], "default": [{"harness": name}]}
                    result = run("routing", "-", stdin=json.dumps(data))
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    actual = resolve(json.loads(result.stdout), None, floor, [], adapters)
                    self.assertEqual(actual, {"harness": name, "capability": floor,
                        "model": adapters[name]["models"][floor], "effort": None, "approval": None})
                    data["default"][0]["effort"] = "high"
                    result = run("routing", "-", stdin=json.dumps(data))
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    actual = resolve(json.loads(result.stdout), None, floor, [], adapters)
                    self.assertIsNone(actual["effort"])
                    self.assertIn(name, actual["omitted_reason"])
                    self.assertIn("high", actual["omitted_reason"])

    def test_no_resolve_command_is_added(self):
        self.assertEqual(run("resolve").returncode, 2)

    def test_invalid_json_and_missing_file_exit_1(self):
        path = self.dir / "routing.json"
        path.write_text("{", encoding="utf-8")
        self.assertEqual(run("routing", str(path)).returncode, 1)
        self.assertEqual(run("routing", str(self.dir / "absent.json")).returncode, 1)



class DispatchExactOutputTests(unittest.TestCase):
    def test_baseline_failures_exact_bytes(self):
        cases = [('units', '# No block', 'contract without a radiant-units block'),
                 ('routing', '{', 'Expecting property name enclosed in double quotes: line 1 column 2 (char 1)')]
        for ident, message in [('docs-only', "rule 'docs-only': harness without an adapter 'unknown-harness'"),
                               ('x harness without an adapter', "rule 'x harness without an adapter': id is not kebab-case")]:
            data = {'schema': 1, 'rules': [{'id': ident, 'when': 'Docs',
                'use': [{'harness': 'unknown-harness' if ident == 'docs-only' else 'codex'}]}],
                'default': [{'harness': 'codex'}]}
            cases.append(('routing', json.dumps(data), message))
        for command, stdin, message in cases:
            with self.subTest(message=message):
                result = run(command, '-', stdin=stdin)
                self.assertEqual((result.returncode, result.stdout, result.stderr),
                                 (1, json.dumps({'errors': [message]}, ensure_ascii=False) + '\n', ''))


if __name__ == "__main__":
    unittest.main()
