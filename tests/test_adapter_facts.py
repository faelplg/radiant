"""Exercise adapter discovery and fact reading without a harness name table."""

import json
from pathlib import Path
import sys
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
            {"provides": [], "cli": "fixture", "efforts": [], "subagents": None}))
        return path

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
