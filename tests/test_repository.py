"""Exercise the repository validator against an isolated copy of this tree."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]


def run(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)


def copy_tracked(destination):
    """Copy the files Git tracks, never local state such as harness worktrees."""
    listing = run("git", "ls-files", "-z", cwd=SOURCE)
    if listing.returncode != 0:
        raise RuntimeError(listing.stderr)
    for relative in filter(None, listing.stdout.split("\0")):
        source = SOURCE / relative
        if source.is_file():
            target = destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)


class RepositoryFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="radiant-repo-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "radiant"
        copy_tracked(self.root)

    def check(self):
        return run(sys.executable, str(self.root / "validators/check_repository.py"))


class RepositoryCheckTests(RepositoryFixture):
    """Without Git metadata, the validator scans the files on disk."""

    def test_current_tree_passes(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def assert_practice_failure(self, relative, message):
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(relative, result.stderr)
        self.assertIn(message, result.stderr)

    def test_practice_card_missing_section_fails(self):
        relative = "engineering/practices/tdd.md"
        path = self.root / relative
        path.write_text(path.read_text(encoding="utf-8").replace("## Verification", "Verification"), encoding="utf-8")
        self.assert_practice_failure(relative, "missing section: Verification")

    def test_practice_card_not_indexed_fails(self):
        text = (self.root / "engineering/practices/tdd.md").read_text(encoding="utf-8")
        (self.root / "engineering/practices/new-practice.md").write_text(text.replace("`tdd`", "`new-practice`"), encoding="utf-8")
        self.assert_practice_failure("engineering/practices/README.md", "card is not indexed: new-practice")

    def test_indexed_practice_without_card_fails(self):
        (self.root / "engineering/practices/adr.md").unlink()
        self.assert_practice_failure("engineering/practices/README.md", "indexed card is missing: adr")

    def test_repeated_index_row_fails(self):
        path = self.root / "engineering/practices/README.md"
        text = path.read_text(encoding="utf-8")
        row = next(line for line in text.splitlines() if line.startswith("| [`tdd`]"))
        path.write_text(text + row + "\n", encoding="utf-8")
        self.assert_practice_failure("engineering/practices/README.md", "repeated practice id: tdd")

    def test_malformed_index_row_fails(self):
        path = self.root / "engineering/practices/README.md"
        path.write_text(path.read_text(encoding="utf-8").replace("[`tdd`](tdd.md)", "tdd"), encoding="utf-8")
        self.assert_practice_failure("engineering/practices/README.md", "first cell must be one sibling card link")

    def test_practice_template_missing_section_fails(self):
        relative = "templates/practice-card.md"
        path = self.root / relative
        path.write_text(path.read_text(encoding="utf-8").replace("## Source", "Source"), encoding="utf-8")
        self.assert_practice_failure(relative, "missing section: Source")

    def test_contract_template_cites_unknown_practice_fails(self):
        relative = "templates/task-contract.md"
        path = self.root / relative
        path.write_text(path.read_text(encoding="utf-8").replace("`test-strategy`", "`no-such-practice`"), encoding="utf-8")
        self.assert_practice_failure(relative, "unknown practice id: no-such-practice")

    def test_contract_rules_fail_with_each_contract_path(self):
        from test_task_contracts import VALID
        for name in ("TC-9001-one.md", "TC-9002-two.md"):
            (self.root / "docs/plans" / name).write_text(
                VALID.replace("`REQUIRED`", "N/A").replace("`tdd`", "unknown")
                .replace("- [ ] The command refuses invalid input.", ""), encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for name in ("TC-9001-one.md", "TC-9002-two.md"):
            for message in ("8. Engineering Check: empty", "unknown practice id: unknown",
                            "12. Acceptance criteria: empty"):
                self.assertIn("docs/plans/" + name + ": ", result.stderr)
                self.assertTrue(any(line.startswith("docs/plans/" + name + ": ")
                                    and message in line for line in result.stderr.splitlines()), result.stderr)

    def test_contract_version_owner_decisions_and_catalog_only(self):
        from test_task_contracts import VALID
        relative = "docs/plans/TC-9003-version.md"
        path = self.root / relative
        for text, message in ((VALID.split("# 18.")[0], "missing section: 18. Owner decisions"),
                              (VALID.replace("`tdd`", "local-test"), "unknown practice id: local-test"),
                              (VALID.replace("0.4", "0.10"), "Template version: unsupported")):
            path.write_text(text, encoding="utf-8")
            self.assert_practice_failure(relative, message)

    def test_contract_glob_excludes_other_markdown(self):
        for name in ("TC-123-short.md", "TC-abcd-other.md", "notes.md"):
            (self.root / "docs/plans" / name).write_text("# Notes\n", encoding="utf-8")
        self.assertEqual(self.check().returncode, 0)

    def test_adapter_missing_a_capability_fails(self):
        path = self.root / "adapters/codex/capabilities.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["light"]
        path.write_text(json.dumps(data), encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("adapters/codex/capabilities.json", result.stderr)

    def test_adapter_without_capabilities_file_fails(self):
        (self.root / "adapters/claude-code/capabilities.json").unlink()
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("adapters/claude-code", result.stderr)

    def test_template_units_example_must_validate(self):
        path = self.root / "templates/task-contract.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("role: radiant-dev", "role: radiant-x", 1), encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("templates/task-contract.md", result.stderr)

    def test_routing_example_with_unknown_harness_fails(self):
        path = self.root / "docs/routing.example.json"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace('"claude-code"', '"copilot"', 1), encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("docs/routing.example.json", result.stderr)

    def test_adapter_missing_from_global_block_fails(self):
        adapter = self.root / "adapters/new-harness"
        adapter.mkdir()
        shutil.copy2(self.root / "adapters/codex/capabilities.json", adapter / "capabilities.json")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("adapters/global.template.md", result.stderr)

    def test_agent_with_unknown_role_or_capability_fails(self):
        path = self.root / "skills/radiant-delegation/agents.json"
        original = path.read_text(encoding="utf-8")
        for field, value in (("role", "missing"), ("capability", "turbo"), ("access", "admin")):
            with self.subTest(field=field):
                data = json.loads(original)
                data["agents"][0][field] = value
                path.write_text(json.dumps(data), encoding="utf-8")
                result = self.check()
                self.assertEqual(result.returncode, 1)
                self.assertIn("agents.json", result.stderr)
                path.write_text(original, encoding="utf-8")

    def test_provides_with_unknown_requirement_fails(self):
        path = self.root / "adapters/codex/provides.json"
        path.write_text(json.dumps({"provides": ["turbo"]}), encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("adapters/codex/provides.json", result.stderr)

    def test_broken_adapter_files_use_relative_posix_labels(self):
        for name, broken in (("provides.json", {"provides": [], "efforts": [], "subagents": None}),
                             ("capabilities.json", {})):
            with self.subTest(name=name):
                relative = "adapters/codex/" + name
                path = self.root / relative
                original = path.read_bytes()
                path.write_text(json.dumps(broken), encoding="utf-8")
                result = self.check()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("\n" + relative + ": ", result.stderr)
                self.assertNotIn(str(self.root), result.stderr)
                path.write_bytes(original)

    def test_adapter_without_provides_fails(self):
        (self.root / "adapters/claude-code/provides.json").unlink()
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("adapters/claude-code", result.stderr)


class FixtureAdapterTests(RepositoryFixture):
    def setUp(self):
        super().setUp()
        self.adapter = self.root / "adapters/fixture-harness"
        self.adapter.mkdir()
        (self.adapter / "README.md").write_text("# Fixture adapter\n")
        # Read model values from an adapter instead of duplicating model IDs.
        shutil.copy2(self.root / "adapters/codex/capabilities.json", self.adapter / "capabilities.json")
        self.facts = {"provides": [], "cli": "fixture", "efforts": ["first", "last"],
                      "vendor": json.loads((self.root / "adapters/codex/provides.json").read_text())["vendor"],
                      "subagents": {"template": "profile.txt", "extension": ".fixture",
                                    "read_access": "fixture read access\n"}}
        (self.adapter / "profile.txt").write_text("{{NAME_JSON}}\n{{MODEL_JSON}}\n{{ACCESS}}{{INSTRUCTIONS}}\n")
        self.save_facts()
        block = self.root / "adapters/global.template.md"
        block.write_text(block.read_text().replace("<!-- radiant:end -->",
                         "adapters/fixture-harness/README.md\n<!-- radiant:end -->"))

    def save_facts(self):
        (self.adapter / "provides.json").write_text(json.dumps(self.facts))

    def render(self, *args):
        return run(sys.executable, str(self.root / "adapters/render_bootstrap.py"),
                   "--adapter", "fixture-harness", *args)

    def test_fixture_passes_repository_routing_and_rendering(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        routing = self.root / "fixture-routing.json"
        data = {"schema": 1, "rules": [{"id": "fixture", "when": "Fixture work",
                "use": [{"harness": "fixture-harness", "effort": "last"}]}],
                "default": [{"harness": "fixture-harness"}]}
        routing.write_text(json.dumps(data))
        result = run(sys.executable, str(self.root / "validators/check_dispatch.py"), "routing", str(routing))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), data)
        target = self.root / "rendered"
        result = self.render("--agents-dir", str(target))
        self.assertEqual(result.returncode, 0, result.stderr)
        agents = json.loads((self.root / "skills/radiant-delegation/agents.json").read_text())["agents"]
        models = json.loads((self.adapter / "capabilities.json").read_text())
        self.assertEqual(sorted(p.name for p in target.iterdir()), sorted(a["name"] + ".fixture" for a in agents))
        for agent in agents:
            text = (target / (agent["name"] + ".fixture")).read_text()
            self.assertTrue(text.startswith(json.dumps(agent["name"]) + "\n" + json.dumps(models[agent["capability"]]) + "\n"))
            self.assertEqual("fixture read access\n" in text, agent["access"] == "read")
            self.assertIn(str(self.root / "skills/radiant-delegation/SKILL.md"), text)
            self.assertNotIn("{{", text)

    def test_fixture_schema2_routing_and_reference_resolution(self):
        data = {"schema": 2, "policy": {"rules": [{"id": "fixture", "when": "Fixture work",
            "resolve": "work", "capability": "standard"}], "default": "work"},
            "resolution": {"work": [{"harness": "fixture-harness", "effort": "last"}]}}
        routing = self.root / "fixture-routing.json"
        routing.write_text(json.dumps(data))
        result = run(sys.executable, str(self.root / "validators/check_dispatch.py"), "routing", str(routing))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["rules"][0]["use"],
                         [{"harness": "fixture-harness", "effort": "last", "capability": "standard"}])
        script = """
import json
from pathlib import Path
import sys
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "validators"))
from adapter_facts import load_adapters
from dispatch_formats import load_requirements
from routing_resolution import fold, resolve
adapters = load_adapters(root, load_requirements(root / "skills/radiant-delegation/requirements.json"))
view = fold(json.loads((root / "fixture-routing.json").read_text()))
print(json.dumps(resolve(view, "fixture", "light", [], adapters)))
"""
        result = run(sys.executable, "-c", script, str(self.root))
        self.assertEqual(result.returncode, 0, result.stderr)
        models = json.loads((self.adapter / "capabilities.json").read_text())
        self.assertEqual(json.loads(result.stdout), {"harness": "fixture-harness", "capability": "standard",
            "model": models["standard"], "effort": "last", "approval": None})

    def test_null_subagents_pass_repository_but_are_not_a_render_choice(self):
        self.facts["subagents"] = None
        self.save_facts()
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.render()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("invalid choice", result.stderr)

    def test_malicious_extension_is_refused_before_rendering(self):
        self.facts["subagents"]["extension"] = ".//../../outside"
        self.save_facts()
        target = self.root / "rendered"
        for result in (self.check(), self.render("--agents-dir", str(target))):
            with self.subTest(command=result.args):
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("adapters/fixture-harness/provides.json", result.stderr)
                self.assertIn("subagents.extension", result.stderr)
                self.assertEqual(result.stdout, "")
        self.assertFalse(target.exists())
        self.assertFalse((self.root / "outside").exists())

    def test_global_block_integration_supports_null_subagents(self):
        from test_integration import IntegrationTests
        self.facts["subagents"] = None
        self.save_facts()
        # Exercise the actual integration check against an added null adapter.
        check = IntegrationTests("test_global_block_is_neutral_and_names_every_adapter")
        check.root = self.root
        check.project = self.root
        check.test_global_block_is_neutral_and_names_every_adapter()

    def test_repository_names_each_missing_adapter_file(self):
        for name in ("README.md", "capabilities.json", "provides.json"):
            path = self.adapter / name
            original = path.read_bytes()
            path.unlink()
            result = self.check()
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("adapters/fixture-harness/" + name, result.stderr)
            path.write_bytes(original)

    def test_repository_names_file_and_each_provides_refusal(self):
        original = dict(self.facts)
        for key in original:
            with self.subTest(missing=key):
                self.facts = dict(original)
                del self.facts[key]
                self.save_facts()
                result = self.check()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("adapters/fixture-harness/provides.json", result.stderr)
                self.assertIn(key, result.stderr)
        self.facts = dict(original, extra=True)
        self.save_facts()
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("extra", result.stderr)



class GitRepositoryCheckTests(RepositoryFixture):
    """Inside a Git checkout, the validator lists documents through Git."""

    def setUp(self):
        super().setUp()
        self.assertEqual(run("git", "init", "-q", cwd=self.root).returncode, 0)
        self.assertEqual(run("git", "add", ".", cwd=self.root).returncode, 0)

    def test_current_tree_passes(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_ignored_harness_worktree_is_not_scanned(self):
        # Harness sessions keep full checkouts under .claude/worktrees/, excluded by Git.
        copy_tracked(self.root / ".claude/worktrees/session")
        exclude = self.root / ".git/info/exclude"
        exclude.write_text(exclude.read_text() + ".claude/worktrees/\n", encoding="utf-8")
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_unignored_second_constitution_still_fails(self):
        copy = self.root / "drafts/CONSTITUTION.md"
        copy.parent.mkdir()
        shutil.copy2(self.root / "constitution/CONSTITUTION.md", copy)
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("single normative body", result.stderr)

    def test_git_failure_is_reported_instead_of_scanning_disk(self):
        (self.root / ".git/index").write_bytes(b"not an index")
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("git ls-files", result.stderr)



class RepositoryExactOutputTests(RepositoryFixture):
    def test_pass_exact_pattern(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertRegex(result.stdout, r'^PASS: [0-9]+ documents; [0-9]+ local links\.\n$')
        self.assertEqual(result.stderr, '')

    def test_content_errors_exact_bytes(self):
        (self.root / 'docs/x.md').write_text('[missing](missing.md)\n')
        path = self.root / 'docs/routing.example.json'
        data = json.loads(path.read_text())
        data['policy']['rules'][0]['resolve'] = 'nope'
        path.write_text(json.dumps(data))
        result = self.check()
        self.assertEqual((result.returncode, result.stdout, result.stderr), (1, '',
            "FAIL:\ndocs/routing.example.json: rule 'build' resolve: reference to unknown resolution 'nope'\n"
            'broken link: docs/x.md: missing.md\n'))

    def test_aborted_exact_bytes(self):
        path = self.root / 'docs/routing.example.json'
        path.unlink()
        result = self.check()
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (1, '', f"FAIL: [Errno 2] No such file or directory: '{path.resolve()}'\n"))


if __name__ == "__main__":
    unittest.main()
