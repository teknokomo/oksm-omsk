"""Тесты репозитория OKSM-OMSK: профиль OMSK-MEA, реализация omsk-meta-core и исследования."""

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
RESEARCH = ROOT / "research" / "2026-12-27-metropolis-documentation-methodology"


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
            CORE / "tests" / "test_core.py",
            RESEARCH / "prompt.md",
            RESEARCH / "README.md",
            RESEARCH / "synthesis.md",
            RESEARCH / "gemini-report.md",
            RESEARCH / "gemini-sources.json",
            RESEARCH / "chatgpt-report.md",
            RESEARCH / "chatgpt-sources.json",
            RESEARCH / "chatgpt-search-sources.json",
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

    def test_research_reports_and_sources(self):
        readme = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("deleted_chats", readme)
        self.assertIn("39c86b04c1f06c35", readme)
        self.assertIn("6b303c07-9370-83ed-9c60-badd6ad399e9", readme)
        self.assertIn("synthesis.md", readme)

        gem = (RESEARCH / "gemini-report.md").read_text(encoding="utf-8")
        self.assertGreater(len(gem), 60000)
        self.assertIn("Методология", gem)
        self.assertNotIn("\ufffd", gem)
        gem_sources = json.loads((RESEARCH / "gemini-sources.json").read_text(encoding="utf-8"))
        self.assertEqual(len(gem_sources), 205)

        cg = (RESEARCH / "chatgpt-report.md").read_text(encoding="utf-8")
        self.assertGreater(len(cg), 50000)
        self.assertTrue(cg.startswith("# Методология профессионального описания мегаполиса"))
        self.assertNotIn("\ufffd", cg)
        self.assertIn("OMSK-MEA", cg)
        cg_sources = json.loads((RESEARCH / "chatgpt-sources.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cg_sources), 54)
        numbers = sorted(n for s in cg_sources for n in s["numbers"])
        self.assertEqual(numbers, list(range(1, 71)))
        search = json.loads((RESEARCH / "chatgpt-search-sources.json").read_text(encoding="utf-8"))
        self.assertEqual(len(search["searches"]), 224)
        self.assertEqual(len(search["result_groups"]), 62)

        synthesis = (RESEARCH / "synthesis.md").read_text(encoding="utf-8")
        for needle in ("OMSK-MEA", "OKSM", "L0–L6", "LadybugDB", "КСИ", "ПДн", "90"):
            self.assertIn(needle, synthesis, needle)


if __name__ == "__main__":
    unittest.main()
