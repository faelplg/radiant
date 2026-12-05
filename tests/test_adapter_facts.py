"""Exercise adapter discovery and fact reading without a harness name table."""

import json
import re
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "validators"))

from adapter_facts import discover_adapters, read_adapter  # noqa: E402


class AdapterFactsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "adapters").mkdir()

    def adapter(self, name="fixture-harness"):
        path = self.root / "adapters" / name
        path.mkdir()
        (path / "README.md").write_text("# Fixture adapter\n")
        (path / "capabilities.json").write_text(json.dumps(
            {tier: "fixture-" + tier for tier in ("deep", "standard", "light")}))
        (path / "provides.json").write_text(json.dumps(
            {"provides": [], "cli": "fixture", "efforts": [], "subagents": None,
             "vendor": json.loads((SOURCE / "adapters/codex/provides.json").read_text())["vendor"]}))
        return path

    def test_unmodified_fixture_reads(self):
        data = read_adapter(self.adapter(), set())
        self.assertEqual(data["cli"], "fixture")
        self.assertEqual(set(data["models"]), {"deep", "standard", "light"})

    def test_vendor_declarations_and_cli_relations(self):
        facts = {name: read_adapter(path, {"browser"})
                 for name, path in discover_adapters(SOURCE).items()}
        for data in facts.values():
            self.assertRegex(data["vendor"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertEqual(facts["agy"]["cli"], facts["agy-claude"]["cli"])
        self.assertNotEqual(facts["agy"]["vendor"], facts["agy-claude"]["vendor"])
        self.assertNotEqual(facts["agy-claude"]["cli"], facts["claude-code"]["cli"])
        self.assertEqual(facts["agy-claude"]["vendor"], facts["claude-code"]["vendor"])

    def test_core_contains_no_declared_vendor_values(self):
        vendors = {read_adapter(path, {"browser"})["vendor"]
                   for path in discover_adapters(SOURCE).values()}
        self.assertTrue(vendors)
        for directory in ("validators", "skills", "constitution", "engineering", "templates"):
            for path in (SOURCE / directory).rglob("*"):
                if not path.is_file() or "__pycache__" in path.parts:
                    continue
                text = path.read_text(encoding="utf-8")
                for vendor in vendors:
                    with self.subTest(path=path.relative_to(SOURCE), vendor=vendor):
                        self.assertIsNone(re.search(r"\b" + re.escape(vendor) + r"\b", text, re.I))

    def test_discovery_requires_all_three_files(self):
        complete = self.adapter()
        for missing in ("README.md", "capabilities.json", "provides.json"):
            path = self.adapter("missing-" + missing.replace(".", "-"))
            (path / missing).unlink()
        (self.root / "adapters/empty").mkdir()
        (self.root / "adapters/plain-file").write_text("not a directory")
        self.assertEqual(discover_adapters(self.root), {"fixture-harness": complete})

    def test_required_names_must_be_files(self):
        path = self.adapter()
        (path / "README.md").unlink()
        (path / "README.md").mkdir()
        self.assertEqual(discover_adapters(self.root), {})

    def test_reader_keeps_models_and_provides_compatible_with_demerzel(self):
        for path in discover_adapters(SOURCE).values():
            with self.subTest(adapter=path.name):
                data = read_adapter(path, {"browser"})
                self.assertEqual(set(data["models"]), {"deep", "standard", "light"})
                self.assertTrue(all(isinstance(v, str) for v in data["models"].values()))
                self.assertTrue(all(isinstance(v, str) for v in data["provides"]))
                self.assertEqual(data["provides"], json.loads((path / "provides.json").read_text())["provides"])

    def test_agy_siblings_share_cli_without_effort_or_subagent_rendering(self):
        adapters = discover_adapters(SOURCE)
        self.assertLessEqual({"codex", "claude-code", "agy", "agy-claude", "agy-orchestrator"},
                             set(adapters))
        for name in ("agy", "agy-claude", "agy-orchestrator"):
            with self.subTest(adapter=name):
                facts = read_adapter(adapters[name], {"browser"})
                for key, expected in (("cli", "agy"), ("efforts", []),
                                      ("provides", []), ("subagents", None)):
                    self.assertEqual(facts[key], expected)
                self.assertEqual(set(facts["models"]), {"deep", "standard", "light"})
                if name == "agy-orchestrator":
                    self.assertEqual(len(set(facts["models"].values())), 1)

    def test_agy_siblings_are_not_subagent_render_choices(self):
        for name in ("agy", "agy-claude", "agy-orchestrator"):
            with self.subTest(adapter=name):
                # Check discovery too: argparse's refusal alone also passes for absent adapters.
                self.assertIn(name, discover_adapters(SOURCE))
                result = subprocess.run([sys.executable,
                    str(SOURCE / "adapters/render_bootstrap.py"), "--adapter", name,
                    "--agents-dir", str(self.root / name)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 2)
                self.assertIn("invalid choice", result.stderr)
                self.assertFalse((self.root / name).exists())

    def test_global_block_names_every_agy_sibling(self):
        result = subprocess.run([sys.executable, str(SOURCE / "adapters/render_bootstrap.py")],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ("agy", "agy-claude", "agy-orchestrator"):
            self.assertIn("adapters/" + name + "/README.md", result.stdout)

    def test_reader_names_file_and_invalid_key(self):
        path = self.adapter()
        data = json.loads((path / "provides.json").read_text())
        del data["cli"]
        (path / "provides.json").write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, r"provides.json.*cli"):
            read_adapter(path, set())

    def test_reader_refuses_invalid_models(self):
        path = self.adapter()
        for models in ({"deep": "fixture"}, {tier: [] for tier in ("deep", "standard", "light")}):
            with self.subTest(models=models):
                (path / "capabilities.json").write_text(json.dumps(models))
                with self.assertRaisesRegex(ValueError, "capabilities.json"):
                    read_adapter(path, set())


if __name__ == "__main__":
    unittest.main()
