"""Exercise the actual bootstrap and pin commands in isolated repositories."""

import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest

try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None


SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "validators"))

from adapter_facts import discover_adapters  # noqa: E402


def run(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="radiant-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "Radiant relocated ç"
        self.project = Path(self.temp.name) / "New product"
        self.project.mkdir()
        self.root.mkdir()
        # Copy only the shared layers: the consumer must work without anything else.
        for directory in ("constitution", "docs", "skills", "templates", "adapters", "validators", "engineering"):
            shutil.copytree(SOURCE / directory, self.root / directory,
                            ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2(SOURCE / ".gitignore", self.root / ".gitignore")
        self.assertEqual(run("git", "init", "-q", cwd=self.root).returncode, 0)
        self.assertEqual(run("git", "add", ".", cwd=self.root).returncode, 0)
        commit = run("git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                     "-c", "commit.gpgsign=false", "commit", "-qm", "test: initialize fixture", cwd=self.root)
        self.assertEqual(commit.returncode, 0, commit.stderr)
        self.revision = run("git", "rev-parse", "HEAD", cwd=self.root).stdout.strip()
        self.config = json.loads((SOURCE / "templates/radiant-project.json").read_text())
        self.config["radiant_revision"] = self.revision
        self.write_map()

    def write_map(self):
        (self.project / ".radiant.json").write_text(json.dumps(self.config), encoding="utf-8")

    def gate(self):
        return run(sys.executable, str(self.root / "validators/check_project.py"), str(self.project),
                   cwd=self.project)

    def render(self, *args):
        return run(sys.executable, str(self.root / "adapters/render_bootstrap.py"), *args,
                   cwd=self.project)

    def assert_hold(self):
        result = self.gate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("HOLD:", result.stderr)

    def profile(self, content):
        (self.project / "PROFILE.md").write_text(content, encoding="utf-8")
        self.config["engineering_profile"] = "PROFILE.md"
        self.write_map()

    def assert_profile_hold(self, content):
        self.profile(content)
        result = self.gate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("HOLD:", result.stderr)
        self.assertIn("engineering_profile", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_demerzel_example_profile_passes(self):
        self.profile((SOURCE / "docs/engineering-profile.example.md").read_text(encoding="utf-8"))
        result = self.gate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith(f"PASS: Radiant {self.revision};"))
        self.assertIn("typescript-bun", result.stdout)

    def test_profile_accepts_known_pack_and_names_it_after_pass_prefix(self):
        self.profile("- Stack pack: `typescript-bun`\n")
        result = self.gate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith(f"PASS: Radiant {self.revision};"))
        self.assertIn("typescript-bun", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_profile_without_pack_or_with_none_preserves_output(self):
        expected = (f"PASS: Radiant {self.revision}; pin and paths checked. "
                    "Task authorization is separate.\n")
        for content in ("# Existing Profile\n", "- Stack pack: `none`\n"):
            with self.subTest(content=content):
                self.profile(content)
                result = self.gate()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected)

    def test_profile_with_bom_rejects_unknown_pack(self):
        self.assert_profile_hold("\ufeff- Stack pack: `no-such-pack`\n")

    def test_undecodable_profile_names_engineering_profile(self):
        self.profile("# Existing Profile\n")
        (self.project / "PROFILE.md").write_bytes(b"# Existing Profile\n\xff")
        result = self.gate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("HOLD: engineering_profile:", result.stderr)
        self.assertIn("cannot read Profile", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_unreadable_profile_names_engineering_profile(self):
        self.profile("- Stack pack: `typescript-bun`\n")
        # Inject an OS read failure after path validation, even when running as root.
        script = """
from pathlib import Path
import runpy
import sys
from unittest.mock import patch
profile = Path(sys.argv[3]).resolve()
read_text = Path.read_text
def read(path, *args, **kwargs):
    if path == profile:
        raise OSError("fixture read denied")
    return read_text(path, *args, **kwargs)
sys.argv = sys.argv[1:3]
with patch.object(Path, "read_text", read):
    sys.path.insert(0, str(Path(sys.argv[0]).parent))
    runpy.run_path(sys.argv[0], run_name="__main__")
"""
        result = run(sys.executable, "-c", script,
                     str(self.root / "validators/check_project.py"), str(self.project),
                     str(self.project / "PROFILE.md"), cwd=self.project)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("HOLD: engineering_profile:", result.stderr)
        self.assertIn("cannot read Profile: fixture read denied", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_profile_rejects_directory_as_pack(self):
        (self.root / "engineering/stacks/example.md").mkdir()
        self.assert_profile_hold("- Stack pack: `example`\n")

    def test_profile_rejects_unknown_pack(self):
        self.assert_profile_hold("- Stack pack: `no-such-pack`\n")

    def test_profile_rejects_readme_pack(self):
        self.assert_profile_hold("- Stack pack: `README`\n")

    def test_profile_rejects_lowercase_readme_pack(self):
        self.assert_profile_hold("- Stack pack: `readme`\n")

    def test_profile_rejects_path_pack(self):
        self.assert_profile_hold("- Stack pack: `../templates/spec`\n")

    def test_profile_rejects_empty_pack(self):
        self.assert_profile_hold("- Stack pack: ``\n")

    def test_profile_rejects_unquoted_pack(self):
        self.assert_profile_hold("- Stack pack: typescript-bun\n")

    def test_profile_rejects_repeated_pack_lines(self):
        for value in ("typescript-bun", "none"):
            with self.subTest(value=value):
                self.assert_profile_hold(f"- Stack pack: `{value}`\n" * 2)

    def test_profile_ignores_fenced_pack_lines(self):
        for marker in ("```", "~~~~"):
            with self.subTest(marker=marker):
                self.profile(f"{marker}text\n- Stack pack: `no-such-pack`\n"
                             f"{marker}\n- Stack pack: `typescript-bun`\n")
                result = self.gate()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.startswith(f"PASS: Radiant {self.revision};"))
                self.assertIn("typescript-bun", result.stdout)

    def test_null_profile_does_not_read_unselected_profile(self):
        (self.project / "PROFILE.md").write_bytes(b"\xff- Stack pack: `no-such-pack`")
        result = self.gate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("Stack pack", result.stdout)

    def test_checkout_without_stack_index_is_incomplete(self):
        index = self.root / "engineering/stacks/README.md"
        index.unlink()
        # Commit the deletion so the dirty-checkout gate cannot mask the check.
        self.assertEqual(run("git", "add", ".", cwd=self.root).returncode, 0)
        result = run("git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                     "-c", "commit.gpgsign=false", "commit", "-qm", "test: remove index", cwd=self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.config["radiant_revision"] = run("git", "rev-parse", "HEAD", cwd=self.root).stdout.strip()
        self.write_map()
        result = self.gate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("HOLD: incomplete Radiant checkout", result.stderr)

    def test_new_project_then_local_state_without_copying_core(self):
        self.assertEqual(self.gate().returncode, 0)
        folder = self.project / "docs/project"
        folder.mkdir(parents=True)
        for field in ("frame", "spec", "plan"):
            target = folder / f"{field.upper()}.md"
            target.write_text(f"# {field}\nProject-specific state.\n", encoding="utf-8")
            self.config[field] = target.relative_to(self.project).as_posix()
        contracts = folder / "contracts"
        contracts.mkdir()
        (contracts / "ACTIVE.md").write_text("Current contract: none.\n", encoding="utf-8")
        self.config["contracts"] = "docs/project/contracts"
        self.config["active_contract"] = "docs/project/contracts/ACTIVE.md"
        self.write_map()
        result = self.gate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.project / "constitution").exists())
        self.assertFalse((self.project / "skills").exists())

    def test_mismatched_and_symbolic_revisions_are_rejected(self):
        for revision in ("0" * 40, "HEAD", "main", "RADIANT_COMMIT"):
            with self.subTest(revision=revision):
                self.config["radiant_revision"] = revision
                self.write_map()
                self.assert_hold()

    def test_dirty_tracked_staged_and_untracked_are_rejected(self):
        target = self.root / "constitution/CONSTITUTION.md"
        original = target.read_bytes()
        target.write_bytes(original + b"\nchanged\n")
        self.assert_hold()
        target.write_bytes(original)
        extra = self.root / "new-rule.md"
        extra.write_text("new rule\n", encoding="utf-8")
        self.assert_hold()
        self.assertEqual(run("git", "add", "new-rule.md", cwd=self.root).returncode, 0)
        self.assert_hold()

    def test_new_radiant_commit_requires_explicit_consumer_adoption(self):
        constitution = self.root / "constitution/CONSTITUTION.md"
        constitution.write_bytes(constitution.read_bytes() + b"\nFixture amendment.\n")
        self.assertEqual(run("git", "add", ".", cwd=self.root).returncode, 0)
        result = run("git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                     "-c", "commit.gpgsign=false", "commit", "-qm", "test: amend fixture", cwd=self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_hold()
        self.assertEqual(json.loads((self.project / ".radiant.json").read_text())["radiant_revision"],
                         self.revision)
        self.config["radiant_revision"] = run("git", "rev-parse", "HEAD", cwd=self.root).stdout.strip()
        self.write_map()
        self.assertEqual(self.gate().returncode, 0)

    def test_bad_paths_and_wrong_types_are_rejected(self):
        outside = Path(self.temp.name) / "outside.md"
        outside.write_text("outside\n", encoding="utf-8")
        (self.project / "escape.md").symlink_to(outside)
        for value in ("missing.md", "../outside.md", str(outside), "escape.md", ".", "", 3):
            with self.subTest(value=value):
                self.config["frame"] = value
                self.write_map()
                self.assert_hold()

    def test_maintenance_is_optional_and_may_not_exist_yet(self):
        self.config.pop("maintenance", None)
        self.write_map()
        self.assertEqual(self.gate().returncode, 0)
        for value in (None, "ops/maintenance"):
            with self.subTest(value=value):
                self.config["maintenance"] = value
                self.write_map()
                result = self.gate()
                self.assertEqual(result.returncode, 0, result.stderr)
        (self.project / "ops/maintenance").mkdir(parents=True)
        self.assertEqual(self.gate().returncode, 0)

    def test_maintenance_rejects_escapes_and_files(self):
        outside = Path(self.temp.name) / "outside-dir"
        outside.mkdir()
        (self.project / "escape-dir").symlink_to(outside)
        (self.project / "report.md").write_text("x\n", encoding="utf-8")
        for value in ("../outside-dir", str(outside), "escape-dir", "report.md", "", ".", 3):
            with self.subTest(value=value):
                self.config["maintenance"] = value
                self.write_map()
                self.assert_hold()

    def test_invalid_duplicate_and_missing_map_are_rejected(self):
        mapping = self.project / ".radiant.json"
        for content in ("{", "[]", '{}', '{"radiant_revision":"a","radiant_revision":"b"}'):
            mapping.write_text(content, encoding="utf-8")
            self.assert_hold()
        mapping.unlink()
        self.assert_hold()

    def test_global_output_is_small_portable_and_non_destructive(self):
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(str(self.root), result.stdout)
        self.assertNotIn(str(SOURCE), result.stdout)
        self.assertLess(len(result.stdout.encode()), 1024)
        self.assertNotIn("Artigo", result.stdout)
        output = self.root / ".local/global.md"
        self.assertEqual(self.render("--output", str(output)).returncode, 0)
        self.assertEqual(output.read_text(encoding="utf-8"), result.stdout)
        self.assertEqual(self.gate().returncode, 0)  # Generated output is ignored.
        output.write_text("existing preferences\n", encoding="utf-8")
        self.assertNotEqual(self.render("--output", str(output)).returncode, 0)
        self.assertEqual(output.read_text(), "existing preferences\n")
        link = self.project / "global-link.md"
        link.symlink_to(output)
        self.assertNotEqual(self.render("--output", str(link)).returncode, 0)
        self.assertEqual(output.read_text(), "existing preferences\n")

    def test_global_block_is_neutral_and_names_every_adapter(self):
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith("<!-- radiant:begin -->\n"))
        self.assertTrue(result.stdout.endswith("<!-- radiant:end -->\n"))
        for adapter in discover_adapters(self.root):
            with self.subTest(adapter=adapter):
                self.assertIn(f"adapters/{adapter}/README.md", result.stdout)
        for adapter, path in discover_adapters(self.root).items():
            facts = json.loads((path / "provides.json").read_text())
            if facts["subagents"] is None:
                continue
            with self.subTest(flag=adapter):
                self.assertEqual(self.render("--adapter", adapter).stdout, result.stdout)

    def test_agents_dir_requires_adapter(self):
        result = self.render("--agents-dir", str(self.project / "agents"))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.project / "agents").exists())

    def test_agents_dir_refuses_escape_even_if_rendering_returns_unsafe_names(self):
        target = self.project / "agents"
        script = """
import runpy
import sys
namespace = runpy.run_path(sys.argv[1])
main = namespace["main"]
main.__globals__["render_agents"] = lambda *args: {
    "safe.txt": "safe", "../outside.txt": "escape"}
sys.argv = [sys.argv[1], "--adapter", "codex", "--agents-dir", sys.argv[2]]
main()
"""
        result = run(sys.executable, "-c", script,
                     str(self.root / "adapters/render_bootstrap.py"), str(target))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("outside agents directory", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertFalse(target.exists())
        self.assertFalse((self.project / "outside.txt").exists())

    def test_agents_render_one_file_per_profile(self):
        agents = json.loads((self.root / "skills/radiant-delegation/agents.json").read_text())["agents"]
        skill = str(self.root / "skills/radiant-delegation/SKILL.md")
        for adapter, path in discover_adapters(self.root).items():
            facts = json.loads((path / "provides.json").read_text())
            if facts["subagents"] is None:
                continue
            ext = facts["subagents"]["extension"]
            with self.subTest(adapter=adapter):
                models = json.loads((self.root / f"adapters/{adapter}/capabilities.json").read_text())
                target = self.project / f"agents-{adapter}"
                result = self.render("--adapter", adapter, "--agents-dir", str(target))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(sorted(p.name for p in target.iterdir()),
                                 sorted(a["name"] + ext for a in agents))
                for agent in agents:
                    text = (target / (agent["name"] + ext)).read_text(encoding="utf-8")
                    self.assertIn(models[agent["capability"]], text)
                    self.assertIn(json.dumps(skill, ensure_ascii=False)[1:-1]
                                  if adapter == "codex" else skill, text)
                    self.assertNotIn(str(SOURCE), text)
                    if adapter == "claude-code":
                        self.assertTrue(text.startswith("---\n"))
                        self.assertIn("disallowedTools: Agent", text)

    @unittest.skipUnless(tomllib, "tomllib requires Python 3.11+")
    def test_codex_agents_are_valid_toml(self):
        target = self.project / "agents"
        self.assertEqual(self.render("--adapter", "codex", "--agents-dir", str(target)).returncode, 0)
        for path in target.iterdir():
            data = tomllib.loads(path.read_text(encoding="utf-8"))
            self.assertLessEqual({"name", "description", "model", "developer_instructions"}, set(data))
            self.assertIn(str(self.root), data["developer_instructions"])

    def test_read_only_profiles_get_least_privilege(self):
        agents = json.loads((self.root / "skills/radiant-delegation/agents.json").read_text())["agents"]
        claude, codex = self.project / "claude", self.project / "codex"
        self.assertEqual(self.render("--adapter", "claude-code", "--agents-dir", str(claude)).returncode, 0)
        self.assertEqual(self.render("--adapter", "codex", "--agents-dir", str(codex)).returncode, 0)
        self.assertEqual({a["name"] for a in agents if a["access"] == "read"},
                         {"radiant-research", "radiant-grill"})
        for agent in agents:
            with self.subTest(agent=agent["name"]):
                md = (claude / (agent["name"] + ".md")).read_text(encoding="utf-8")
                toml = (codex / (agent["name"] + ".toml")).read_text(encoding="utf-8")
                if agent["access"] == "read":
                    self.assertIn("tools: Read, Grep, Glob, WebFetch, WebSearch\n", md)
                    self.assertIn('sandbox_mode = "read-only"', toml)
                else:
                    self.assertNotIn("tools:", md)
                    self.assertNotIn("sandbox_mode", toml)

    def test_agents_refuse_any_existing_or_symlinked_target(self):
        target = self.project / "agents"
        target.mkdir()
        (target / "radiant-dev.md").write_text("keep\n", encoding="utf-8")
        self.assertNotEqual(
            self.render("--adapter", "claude-code", "--agents-dir", str(target)).returncode, 0)
        self.assertEqual([p.name for p in target.iterdir()], ["radiant-dev.md"])
        self.assertEqual((target / "radiant-dev.md").read_text(), "keep\n")
        (target / "radiant-dev.md").unlink()
        (target / "radiant-grill.md").symlink_to(self.project / "elsewhere.md")
        self.assertNotEqual(
            self.render("--adapter", "claude-code", "--agents-dir", str(target)).returncode, 0)
        self.assertFalse((self.project / "elsewhere.md").exists())
        self.assertEqual([p.name for p in target.iterdir()], ["radiant-grill.md"])


class WriteExclusiveTests(unittest.TestCase):
    def test_write_exclusive_refuses_destination_equal_to_agents_directory(self):
        write = runpy.run_path(str(SOURCE / "adapters/render_bootstrap.py"))["write_exclusive"]
        with tempfile.TemporaryDirectory(prefix="radiant-write-test-") as folder:
            root = Path(folder)
            target = root / "agents"
            with self.assertRaisesRegex(ValueError, "agents directory"):
                write({target / "safe.txt": "safe", target: "invalid"}, directory=target)
            self.assertEqual(list(root.iterdir()), [])

    def test_write_exclusive_checks_all_resolved_targets_before_writing(self):
        write = runpy.run_path(str(SOURCE / "adapters/render_bootstrap.py"))["write_exclusive"]
        with tempfile.TemporaryDirectory(prefix="radiant-write-test-") as folder:
            root = Path(folder)
            for escape in (root / "agents/../outside.txt", root / "agents-sibling/outside.txt"):
                with self.subTest(escape=escape):
                    target = root / "agents"
                    with self.assertRaisesRegex(ValueError, "outside agents directory"):
                        write({target / "safe.txt": "safe", escape: "escape"}, directory=target)
                    self.assertFalse(target.exists())
                    self.assertEqual(list(root.iterdir()), [])

    def test_write_exclusive_refuses_escape_through_symlinked_parent(self):
        write = runpy.run_path(str(SOURCE / "adapters/render_bootstrap.py"))["write_exclusive"]
        with tempfile.TemporaryDirectory(prefix="radiant-write-test-") as folder:
            root = Path(folder)
            target, outside = root / "agents", root / "outside"
            target.mkdir()
            outside.mkdir()
            (target / "link").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "outside agents directory"):
                write({target / "safe.txt": "safe", target / "link/escape.txt": "escape"},
                      directory=target)
            self.assertEqual([path.name for path in target.iterdir()], ["link"])
            self.assertEqual(list(outside.iterdir()), [])



class PinExactOutputTests(unittest.TestCase):
    setUp = IntegrationTests.setUp
    write_map = IntegrationTests.write_map
    gate = IntegrationTests.gate

    def test_pin_pass_and_mismatch_exact_bytes(self):
        for field in self.config:
            if field != 'radiant_revision':
                self.config[field] = None
        self.write_map()
        result = self.gate()
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0,
            f'PASS: Radiant {self.revision}; pin and paths checked. Task authorization is separate.\n', ''))
        self.config['radiant_revision'] = '0' * 40
        self.write_map()
        result = self.gate()
        self.assertEqual((result.returncode, result.stdout, result.stderr), (1, '',
            'HOLD: checkout revision differs from the pin; do not update the pin automatically\n'))

    def test_failed_git_exact_bytes(self):
        shutil.rmtree(self.root / '.git')
        result = self.gate()
        self.assertEqual((result.returncode, result.stdout, result.stderr), (1, '',
            'HOLD: fatal: not a git repository (or any of the parent directories): .git\n'))


if __name__ == "__main__":
    unittest.main()
