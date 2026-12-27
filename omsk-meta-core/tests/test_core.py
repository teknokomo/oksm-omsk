"""Тесты скелета реализации omsk-meta-core."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

import yaml

CORE = Path(__file__).resolve().parents[1]
REPO_ROOT = CORE.parent
OKSM = REPO_ROOT.parent / "oksm"
sys.path.insert(0, str(OKSM / "validators"))

import validate  # noqa: E402


class OmskMetaCoreTests(unittest.TestCase):
    def test_validator_project_ok(self):
        profile = CORE.parent / "profiles" / "omsk"
        self.assertEqual(validate.validate_project(CORE, profile, []), [])

    def test_config_pins_versions(self):
        cfg = json.loads((CORE / "config" / "omsk-meta-core.config.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["project"], "omsk-meta-core")
        self.assertEqual(cfg["profile"], "omsk-mea")
        self.assertEqual(cfg["standard_version"], "0.1.0")
        self.assertEqual(cfg["profile_version"], "0.1.0")
        self.assertTrue((CORE / cfg["standard"]).resolve().exists())
        self.assertTrue((CORE / cfg["profile_path"]).resolve().exists())

    def test_twenty_directions_and_unique_ids(self):
        data = yaml.safe_load((CORE / "portfolio" / "directions.yaml").read_text(encoding="utf-8"))
        directions = data["directions"]
        self.assertEqual(len(directions), 20)
        self.assertEqual([d["presentation_section"] for d in directions], list(range(3, 23)))
        ids = [d["canonical_id"] for d in directions]
        self.assertEqual(len(set(ids)), 20)
        for d in directions:
            self.assertTrue(d["canonical_id"].startswith("omsk:direction:"))
            self.assertEqual(d["status"], "draft")
            self.assertEqual(d["owner"], "TBD")

    def test_programmes_reference_existing_directions(self):
        dirs = {d["canonical_id"] for d in yaml.safe_load((CORE / "portfolio" / "directions.yaml").read_text(encoding="utf-8"))["directions"]}
        programmes = yaml.safe_load((CORE / "portfolio" / "programmes.yaml").read_text(encoding="utf-8"))["programmes"]
        self.assertGreaterEqual(len(programmes), 10)
        pids = [p["canonical_id"] for p in programmes]
        self.assertEqual(len(set(pids)), len(pids))
        for p in programmes:
            self.assertTrue(p["directions"])
            for ref in p["directions"]:
                self.assertIn(ref, dirs, f"{p['canonical_id']} -> {ref}")

    def test_registries_and_ontology(self):
        standards = yaml.safe_load((CORE / "registry" / "standards.yaml").read_text(encoding="utf-8"))["standards"]
        ids = [s["id"] for s in standards]
        self.assertEqual(len(set(ids)), len(ids))
        self.assertTrue(any(s["status"] == "verify" for s in standards))
        orgs = yaml.safe_load((CORE / "registry" / "organisations.yaml").read_text(encoding="utf-8"))["organisations"]
        self.assertGreaterEqual(len(orgs), 1)
        ontology = yaml.safe_load((CORE / "ontology" / "omsk_core.yaml").read_text(encoding="utf-8"))
        self.assertEqual(ontology["profile_id"], "omsk-mea")
        self.assertEqual(ontology["namespace"], "omsk")
        self.assertTrue((CORE / "ontology" / ontology["extends"]).resolve().is_file())

    def test_required_skeleton_readmes(self):
        for rel in (
            "requirements/README.md",
            "architecture/README.md",
            "ci/README.md",
            "tools/README.md",
            "generated/README.md",
            "domains/README.md",
        ):
            self.assertTrue((CORE / rel).is_file(), rel)
            self.assertGreater((CORE / rel).stat().st_size, 50)
        self.assertTrue(list((CORE / "decisions").glob("ADR-*.md")))


if __name__ == "__main__":
    unittest.main()
