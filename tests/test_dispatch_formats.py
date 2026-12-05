"""Exercise the formats that describe dispatch: requirements, provides, units and routing."""

import copy
from pathlib import Path
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "validators"))

from dispatch_formats import (extract_units_block, validate_provides, validate_routing,  # noqa: E402
                              validate_units)


class ProvidesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.adapter = Path(self.temp.name) / "adapter"
        self.adapter.mkdir()
        (self.adapter / "profile.txt").write_text("{{ACCESS}}")
        self.valid = {"provides": ["browser"], "cli": "fixture",
                      "efforts": ["low", "high"], "subagents": None, "vendor": "acme"}

    def errors(self, data):
        return validate_provides(data, {"browser"}, self.adapter)

    def assertInvalid(self, data, key):
        errors = self.errors(data)
        self.assertTrue(any(key in error for error in errors), errors)

    def test_known_requirement_passes(self):
        self.assertEqual(self.errors(self.valid), [])

    def test_provides_refusals(self):
        for value, message in (([["browser"]], "unknown"), (["turbo"], "unknown"),
                               (["browser", "browser"], "repeated"), (None, "provides")):
            with self.subTest(value=value):
                self.assertInvalid(dict(self.valid, provides=value), message)

    def test_missing_and_unknown_keys_fail(self):
        for key in self.valid:
            with self.subTest(key=key):
                data = dict(self.valid)
                del data[key]
                self.assertInvalid(data, key)
        self.assertInvalid(dict(self.valid, extra=True), "extra")
        self.assertInvalid([], "provides")

    def test_missing_keys_report_only_the_missing_key(self):
        for key in self.valid:
            with self.subTest(key=key):
                data = dict(self.valid)
                del data[key]
                self.assertEqual(self.errors(data), [f"missing {key!r}"])
        self.assertEqual(self.errors({}), [f"missing {key!r}" for key in sorted(self.valid)])

    def test_missing_subagent_keys_report_only_the_missing_key(self):
        valid = {"template": "profile.txt", "extension": ".fixture", "read_access": "read"}
        for key in valid:
            with self.subTest(key=key):
                subagents = dict(valid)
                del subagents[key]
                self.assertEqual(self.errors(dict(self.valid, subagents=subagents)),
                                 [f"subagents: missing {key!r}"])
        self.assertEqual(self.errors(dict(self.valid, subagents={})),
                         [f"subagents: missing {key!r}" for key in sorted(valid)])

    def test_vendor_is_required(self):
        data = dict(self.valid)
        data.pop("vendor", None)
        self.assertEqual(self.errors(data), ["missing 'vendor'"])

    def test_vendor_rejects_non_string_empty_and_non_kebab(self):
        for value in (None, [], 1, "", "Acme", "acme ", "acme_labs", "acme--labs", "-acme", "acme\n"):
            with self.subTest(value=value):
                self.assertEqual(self.errors(dict(self.valid, vendor=value)),
                                 ["vendor must be a non-empty kebab-case token"])

    def test_vendor_accepts_opaque_kebab_tokens(self):
        for value in ("acme", "acme-labs", "7-labs"):
            with self.subTest(value=value):
                self.assertEqual(self.errors(dict(self.valid, vendor=value)), [])

    def test_cli_refusals(self):
        for value in (None, [], "", " ", "two words", "cli\n", "cli\targ"):
            with self.subTest(value=value):
                self.assertInvalid(dict(self.valid, cli=value), "cli")

    def test_efforts_refusals(self):
        for value in (None, "low", ["low", "low"], [""], [" "], [None], [[]]):
            with self.subTest(value=value):
                self.assertInvalid(dict(self.valid, efforts=value), "efforts")
        self.assertEqual(self.errors(dict(self.valid, efforts=[])), [])

    def test_subagents_valid_shape_and_null(self):
        self.assertEqual(self.errors(dict(self.valid, subagents={
            "template": "profile.txt", "extension": ".fixture", "read_access": "read\n"})), [])
        self.assertEqual(self.errors(dict(self.valid, subagents=None)), [])

    def test_subagents_shape_refusals(self):
        valid = {"template": "profile.txt", "extension": ".fixture", "read_access": "read\n"}
        for value in ([], "yes", {}, dict(valid, extra=True)):
            with self.subTest(value=value):
                self.assertInvalid(dict(self.valid, subagents=value), "subagents")
        for key in valid:
            data = dict(valid)
            del data[key]
            self.assertInvalid(dict(self.valid, subagents=data), key)
        for key, value in (("template", None), ("template", []), ("template", ""),
                           ("extension", "txt"), ("extension", None),
                           ("read_access", None)):
            with self.subTest(key=key, value=value):
                self.assertInvalid(dict(self.valid, subagents=dict(valid, **{key: value})), key)

    def test_template_must_be_a_file_within_adapter(self):
        outside = self.adapter.parent / "outside.txt"
        outside.write_text("outside")
        (self.adapter / "escape.txt").symlink_to(outside)
        (self.adapter / "folder").mkdir()
        for template in ("missing", "folder", "../outside.txt", str(outside), "escape.txt",
                         str(self.adapter / "profile.txt")):
            with self.subTest(template=template):
                self.assertInvalid(dict(self.valid, subagents={
                    "template": template, "extension": ".fixture", "read_access": "read"}), "template")

    def test_subagent_extension_rejects_paths_and_dot_segments(self):
        for extension in (".//../../outside", "../x", ".foo/bar", r".\..\x",
                          ".", "..", ".foo..bar", ".foo\\bar", ".md."):
            with self.subTest(extension=extension):
                self.assertInvalid(dict(self.valid, subagents={
                    "template": "profile.txt", "extension": extension,
                    "read_access": "read"}), "subagents.extension")

    def test_subagent_extension_accepts_simple_and_compound_suffixes(self):
        for extension in (".md", ".toml", ".prompt.md"):
            with self.subTest(extension=extension):
                self.assertEqual(self.errors(dict(self.valid, subagents={
                    "template": "profile.txt", "extension": extension,
                    "read_access": "read"})), [])


VALID = {"units": [
    {"id": "TC-0025.1", "role": "radiant-dev", "requires": [],
     "objective": "Fetch external sources by rev for the cache.",
     "writes": ["src/sources/", "tests/sources/"], "depends_on": [],
     "done_when": "The tests in tests/sources pass and the cache refuses a mismatched digest."},
    {"id": "TC-0025.2", "role": "radiant-dev", "capability": "deep",
     "capability_reason": "Refusing a digest requires security judgment.",
     "requires": [], "objective": "Wire digest verification into sync.",
     "writes": ["src/sync/"], "depends_on": ["TC-0025.1"],
     "done_when": "bun run check passes and sync refuses content without a matching digest."},
]}
AGENTS = {"radiant-dev": "standard", "radiant-verifier": "deep"}


def variant(**changes):
    """Copy VALID and apply changes to the second unit."""
    data = copy.deepcopy(VALID)
    data["units"][1].update(changes)
    return data


class UnitsTests(unittest.TestCase):
    def errors(self, data):
        return validate_units(data, AGENTS, {"browser"})

    def assertError(self, data, fragment):
        errors = self.errors(data)
        self.assertTrue(any(fragment in error for error in errors), errors)

    def test_valid_units_pass(self):
        self.assertEqual(self.errors(VALID), [])

    def test_overlap_between_independent_units_fails(self):
        self.assertError(variant(depends_on=[], writes=["src/sources"]), "overlap")

    def test_overlap_check_uses_segments(self):
        data = copy.deepcopy(VALID)
        data["units"][0]["writes"] = ["src/sync/"]
        data["units"][1].update(depends_on=[], writes=["src/sync2/"])
        self.assertEqual(self.errors(data), [])

    def test_dependency_cycle_fails(self):
        data = copy.deepcopy(VALID)
        data["units"][0]["depends_on"] = ["TC-0025.2"]
        self.assertError(data, "cycle")

    def test_capability_requires_reason(self):
        data = variant()
        del data["units"][1]["capability_reason"]
        self.assertError(data, "capability_reason")

    def test_unknown_role_requirement_and_key_fail(self):
        for changes, fragment in (({"role": "radiant-x"}, "radiant-x"),
                                  ({"requires": ["turbo"]}, "turbo"),
                                  ({"harness": "codex"}, "harness")):
            with self.subTest(fragment=fragment):
                self.assertError(variant(**changes), fragment)

    def test_ids_must_share_prefix(self):
        self.assertError(variant(id="TC-0026.2", depends_on=["TC-0025.1"]), "prefix")

    def test_escaping_write_path_fails(self):
        for path in ("../x", "/x"):
            with self.subTest(path=path):
                self.assertError(variant(writes=[path]), path)

    def test_non_string_values_are_reported_not_raised(self):
        for changes in ({"role": ["x"]}, {"requires": [["a"]]}, {"capability": ["deep"]},
                        {"depends_on": [["TC-0025.1"]]}, {"writes": [["src/x/"]]}):
            with self.subTest(changes=changes):
                self.assertNotEqual(self.errors(variant(**changes)), [])

    def test_unnormalized_write_paths_fail(self):
        for path in ("./src/sync", "src//sync", ".", "./", "src/./x"):
            with self.subTest(path=path):
                self.assertError(variant(depends_on=[], writes=[path]), repr(path))

    def test_two_blocks_are_refused(self):
        block = "```yaml radiant-units\nunits: []\n```\n"
        with self.assertRaisesRegex(ValueError, "more than one radiant-units block"):
            extract_units_block(block + block)

    def test_block_body_is_extracted(self):
        self.assertEqual(extract_units_block("x\n```yaml radiant-units\nunits: []\n```\n"), "units: []\n")
        self.assertIsNone(extract_units_block("```yaml\na: 1\n```\n"))


ROUTING = {
    "schema": 1,
    "rules": [
        {"id": "ui-browser", "when": "Interface units that need to open and inspect pages",
         "use": [{"harness": "claude-code"}, {"harness": "codex"}],
         "why": "Owner preference for visual inspection"},
        {"id": "independent-critique", "when": "Critique of a Build made by another vendor's model",
         "use": [{"harness": "codex", "capability": "deep"}], "approval": "human"},
    ],
    "default": [{"harness": "claude-code"}],
}
ADAPTERS = {"claude-code", "codex"}


class RoutingTests(unittest.TestCase):
    def assertError(self, data, fragment):
        errors = validate_routing(data, ADAPTERS)
        self.assertTrue(any(fragment in error for error in errors), errors)

    def test_example_passes(self):
        self.assertEqual(validate_routing(ROUTING, ADAPTERS), [])

    def test_unknown_harness_fails(self):
        data = copy.deepcopy(ROUTING)
        data["rules"][0]["use"][0]["harness"] = "copilot"
        self.assertError(data, "'copilot'")

    def test_unknown_approval_fails(self):
        data = copy.deepcopy(ROUTING)
        data["rules"][1]["approval"] = "auto"
        self.assertError(data, "approval")

    def test_repeated_rule_id_fails(self):
        data = copy.deepcopy(ROUTING)
        data["rules"][1]["id"] = "ui-browser"
        self.assertError(data, "repeated")

    def test_non_string_values_are_reported_not_raised(self):
        for path, value in ((("rules", 0, "use", 0, "harness"), ["codex"]),
                            (("rules", 0, "use", 0, "capability"), ["deep"]),
                            (("rules", 0, "id"), ["x"])):
            with self.subTest(path=path):
                data = copy.deepcopy(ROUTING)
                target = data
                for step in path[:-1]:
                    target = target[step]
                target[path[-1]] = value
                self.assertNotEqual(validate_routing(data, ADAPTERS), [])

    def test_unknown_schema_fails(self):
        data = copy.deepcopy(ROUTING)
        data["schema"] = 3
        self.assertError(data, "schema")


def schema2_fixture():
    return {"schema": 2, "policy": {"rules": [
        {"id": "build", "when": "Build", "resolve": "implementation", "why": "Owner preference"}],
        "default": "implementation"},
        "resolution": {"implementation": [{"harness": "codex", "effort": "medium"}]}}


class RoutingSchema2Tests(unittest.TestCase):
    def setUp(self):
        from adapter_facts import load_adapters
        from dispatch_formats import load_requirements
        self.adapters = load_adapters(SOURCE, load_requirements(
            SOURCE / "skills/radiant-delegation/requirements.json"))
        self.data = schema2_fixture()

    def assertError(self, data, *fragments):
        errors = validate_routing(data, self.adapters)
        self.assertTrue(errors, data)
        for fragment in fragments:
            self.assertTrue(any(fragment in error for error in errors), (fragment, errors))

    def test_independent_true_is_accepted(self):
        self.data["policy"]["rules"][0]["independent"] = True
        self.assertEqual(validate_routing(self.data, self.adapters), [])

    def test_independent_other_values_are_refused(self):
        for value in (False, "true", 1, None, [], {}):
            with self.subTest(value=value):
                self.data["policy"]["rules"][0]["independent"] = value
                self.assertEqual(validate_routing(self.data, self.adapters),
                                 ["rule 'build': independent only accepts true"])

    def test_schema1_refuses_independent_as_unknown(self):
        data = {"schema": 1, "rules": [{"id": "critic", "when": "Critique",
            "independent": True, "use": [{"harness": "codex"}]}],
            "default": [{"harness": "codex"}]}
        self.assertEqual(validate_routing(data, self.adapters),
                         ["rule 'critic': unknown key 'independent'"])

    def test_schema2_validates(self):
        self.assertEqual(validate_routing(self.data, self.adapters), [])

    def test_unknown_keys_at_every_level_are_refused(self):
        for path, where in (((), "extra"), (("policy",), "policy"),
                            (("policy", "rules", 0), "build"),
                            (("resolution", "implementation", 0), "implementation")):
            with self.subTest(path=path):
                data = copy.deepcopy(self.data)
                target = data
                for step in path:
                    target = target[step]
                target["extra"] = True
                self.assertError(data, where, "extra")

    def test_missing_required_keys_are_refused(self):
        for path, keys in (((), ("schema", "policy", "resolution")),
                           (("policy",), ("rules", "default")),
                           (("policy", "rules", 0), ("id", "when", "resolve"))):
            for key in keys:
                with self.subTest(path=path, key=key):
                    data = copy.deepcopy(self.data)
                    target = data
                    for step in path:
                        target = target[step]
                    del target[key]
                    self.assertError(data, key)

    def test_policy_fields_keep_schema1_rules(self):
        for key, value, fragment in (("id", "Bad ID", "id"), ("when", "", "when"),
                                      ("why", None, "why"), ("approval", "auto", "approval"),
                                      ("capability", "unknown", "capability"),
                                      ("capability", [], "capability")):
            with self.subTest(key=key, value=value):
                data = copy.deepcopy(self.data)
                data["policy"]["rules"][0][key] = value
                self.assertError(data, fragment)
        data = copy.deepcopy(self.data)
        data["policy"]["rules"] *= 2
        self.assertError(data, "build", "repeated")

    def test_unknown_resolution_references_are_refused(self):
        for key in ("resolve", "default"):
            for value in ("missing", None, []):
                with self.subTest(key=key, value=value):
                    data = copy.deepcopy(self.data)
                    target = data["policy"] if key == "default" else data["policy"]["rules"][0]
                    target[key] = value
                    self.assertError(data, key)

    def test_unreferenced_and_invalid_profile_names_are_refused(self):
        for name in ("unused", "Bad Profile"):
            with self.subTest(name=name):
                data = copy.deepcopy(self.data)
                data["resolution"][name] = [{"harness": "codex"}]
                self.assertError(data, name)

    def test_candidates_keep_schema1_rules(self):
        for candidates in ([], None, [None], [{"harness": []}],
                           [{"harness": "codex", "capability": []}],
                           [{"harness": "codex", "effort": ""}]):
            with self.subTest(candidates=candidates):
                data = copy.deepcopy(self.data)
                data["resolution"]["implementation"] = candidates
                self.assertError(data, "implementation")

    def test_rule_capability_is_a_floor_for_every_shared_candidate(self):
        for capability in ("standard", "light"):
            with self.subTest(capability=capability):
                data = copy.deepcopy(self.data)
                data["policy"]["rules"].append({"id": "critique", "when": "Critique",
                    "resolve": "implementation", "capability": "deep"})
                data["resolution"]["implementation"][0]["capability"] = capability
                self.assertError(data, "critique", "codex", "below")

    def test_schema2_effort_outside_adapter_list_is_refused(self):
        self.data["resolution"]["implementation"][0]["effort"] = "not-accepted"
        self.assertError(self.data, "build", "codex", "not-accepted")

    def test_empty_schema2_effort_has_only_the_nonempty_text_error(self):
        for effort in ("", " ", "\n"):
            with self.subTest(effort=effort):
                self.data["resolution"]["implementation"][0]["effort"] = effort
                self.assertEqual(validate_routing(self.data, self.adapters),
                                 ["resolution 'implementation': effort must be non-empty text"])

    def test_unreferenced_profile_effort_error_has_no_empty_owner_parentheses(self):
        self.data["resolution"]["unused"] = [{"harness": "codex", "effort": "not-accepted"}]
        self.assertEqual(validate_routing(self.data, self.adapters), [
            "resolution 'unused': unreferenced entry",
            "resolution 'unused': harness 'codex' effort 'not-accepted' not listed in adapter efforts"])

    def test_schema1_still_accepts_an_unlisted_nonempty_effort(self):
        data = {"schema": 1, "rules": [], "default": [{"harness": "codex", "effort": "not-accepted"}]}
        self.assertEqual(validate_routing(data, self.adapters), [])

    def test_malformed_schema2_containers_are_reported_not_raised(self):
        for path, value in ((("policy",), []), (("resolution",), []),
                            (("policy", "rules"), {}), (("policy", "rules"), [None]),
                            (("resolution", "implementation"), "bad"), (("schema",), 2.0)):
            with self.subTest(path=path, value=value):
                data = copy.deepcopy(self.data)
                target = data
                for step in path[:-1]:
                    target = target[step]
                target[path[-1]] = value
                self.assertError(data, path[-1])


if __name__ == "__main__":
    unittest.main()
