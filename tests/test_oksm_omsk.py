"""Тесты репозитория OKSM-OMSK: профиль OMSK-MEA и реализация omsk-meta-core."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OKSM = ROOT.parent / "oksm"
PROFILE = ROOT / "profiles" / "omsk"
CORE = ROOT / "omsk-meta-core"


@unittest.skipUnless(OKSM.is_dir(), "репозиторий стандарта OKSM не развёрнут рядом (../oksm)")
class OksmOmskTests(unittest.TestCase):
    def test_files_exist(self):
        paths = [
            ROOT / "README.md",
            ROOT / "README.ru.md",
            ROOT / "AGENTS.md",
            PROFILE / "README.md",
            PROFILE / "profile.yaml",
            PROFILE / "compliance-ru.md",
            CORE / "README.md",
            CORE / "AGENTS.md",
            CORE / "VERSION",
            CORE / "config" / "omsk-meta-core.config.json",
            CORE / "portfolio" / "directions.yaml",
            CORE / "portfolio" / "programmes.yaml",
            CORE / "registry" / "standards.yaml",
            CORE / "registry" / "organisations.yaml",
            CORE / "ontology" / "omsk_core.yaml",
            CORE / "decisions" / "ADR-0001-initial-scope.md",
            CORE / "decisions" / "ADR-0002-experimental-ieo-pilot.md",
            CORE / "experimental" / "eep-001-ieo" / "README.md",
            CORE / "tests" / "test_core.py",
        ]
        for p in paths:
            self.assertTrue(p.exists(), p)

    def test_profile_content(self):
        profile = yaml.safe_load((PROFILE / "profile.yaml").read_text(encoding="utf-8"))
        self.assertEqual(profile["profile_id"], "omsk-mea")
        self.assertEqual(profile["standard"], ">=0.1.0 <1.0.0")
        self.assertEqual(profile["expected_directions_count"], 20)
        profile_text = (PROFILE / "README.md").read_text(encoding="utf-8") + (PROFILE / "compliance-ru.md").read_text(encoding="utf-8")
        for needle in ("OKSM", "Омск", "Омское море", "Киберплан", "20 направлений", "ГОСТ Р 57193-2025", "КСИ", "614"):
            self.assertIn(needle, profile_text, needle)

    def test_core_links_and_config(self):
        cfg = json.loads((CORE / "config" / "omsk-meta-core.config.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["standard_version"], "0.1.0")
        self.assertEqual(cfg["profile"], "omsk-mea")
        self.assertEqual((CORE / cfg["standard"]).resolve(), OKSM.resolve())
        self.assertEqual((CORE / cfg["profile_path"]).resolve(), PROFILE.resolve())

        directions = yaml.safe_load((CORE / "portfolio" / "directions.yaml").read_text(encoding="utf-8"))["directions"]
        self.assertEqual(len(directions), 20)
        self.assertEqual([d["presentation_section"] for d in directions], list(range(3, 23)))
        ontology = yaml.safe_load((CORE / "ontology" / "omsk_core.yaml").read_text(encoding="utf-8"))
        self.assertTrue((CORE / "ontology" / ontology["extends"]).resolve().is_file())

    def test_validators_ok(self):
        validator = str(OKSM / "validators" / "validate.py")
        proc = subprocess.run(
            [sys.executable, validator, "profile", str(PROFILE)],
            capture_output=True, text=True, cwd=str(ROOT),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
        self.assertIn("OK profile", proc.stdout)
        proc = subprocess.run(
            [sys.executable, validator, "project", str(CORE), "--profile", str(PROFILE)],
            capture_output=True, text=True, cwd=str(ROOT),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
        self.assertIn("OK project", proc.stdout)
        proc = subprocess.run(
            [sys.executable, validator, "all"],
            capture_output=True, text=True, cwd=str(OKSM),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
        self.assertIn("OK all", proc.stdout)


if __name__ == "__main__":
    unittest.main()
