import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_catalog", ROOT / "scripts" / "validate_catalog.py"
)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "catalog" / "emulators.json").read_text())

    def test_repository_catalog_is_valid(self):
        self.assertEqual(module.validate(self.data), [])

    def test_ps3_cannot_be_advertised_as_supported(self):
        data = json.loads(json.dumps(self.data))
        next(x for x in data["systems"] if x["id"] == "ps3")["status"] = "candidate"
        self.assertTrue(any("PS3 must be marked unsupported" in e for e in module.validate(data)))

    def test_required_handheld_systems_are_present(self):
        ids = {x["id"] for x in self.data["systems"]}
        self.assertTrue({"gb", "gbc", "gba"}.issubset(ids))

    def test_duplicate_emulator_ids_are_rejected(self):
        data = json.loads(json.dumps(self.data))
        data["emulators"].append(dict(data["emulators"][0]))
        self.assertTrue(any("duplicate emulator id" in e for e in module.validate(data)))

    def test_installable_requires_verified_download(self):
        data = json.loads(json.dumps(self.data))
        data["emulators"][0]["installable"] = True
        self.assertTrue(any("installable requires supported status" in e for e in module.validate(data)))

    def test_download_urls_must_be_https(self):
        data = json.loads(json.dumps(self.data))
        data["emulators"][0]["download_url"] = "http://example.invalid/file.pkg"
        self.assertTrue(any("download_url must be HTTPS" in e for e in module.validate(data)))


    def test_all_emulator_system_references_exist(self):
        system_ids = {x["id"] for x in self.data["systems"]}
        for emulator in self.data["emulators"]:
            self.assertTrue(set(emulator["systems"]).issubset(system_ids))

    def test_unverified_entries_cannot_be_installable(self):
        for emulator in self.data["emulators"]:
            if emulator["status"] != "supported":
                self.assertFalse(emulator["installable"], emulator["id"])

    def test_16_bit_candidates_are_visible_but_not_installable(self):
        entry = next(x for x in self.data["emulators"] if x["id"] == "retroarch-upstream-candidates")
        self.assertEqual(set(entry["systems"]), {"nes", "snes", "genesis"})
        self.assertFalse(entry["installable"])

    def test_generator_emits_platform_mapping(self):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "catalog_data.hpp"
            subprocess.run(
                ["python3", str(ROOT / "scripts" / "generate_catalog_header.py"),
                 str(ROOT / "catalog" / "emulators.json"), str(target)],
                check=True,
            )
            generated = target.read_text()
            self.assertIn('"gb,gbc"', generated)
            self.assertIn('"nes,snes,genesis"', generated)


if __name__ == "__main__":
    unittest.main()
