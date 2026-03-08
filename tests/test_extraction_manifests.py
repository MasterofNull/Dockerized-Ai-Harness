from __future__ import annotations

import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class ExtractionManifestTests(unittest.TestCase):
    def test_aidb_extraction_manifest_exists(self) -> None:
        manifest = yaml.safe_load((REPO_ROOT / "config" / "extraction" / "aidb.yaml").read_text(encoding="utf-8"))
        self.assertEqual(manifest["service"], "aidb")
        self.assertIn("postgres", manifest["dependencies"]["runtime"])
        self.assertIn("secret-guard false positives from upstream examples and credential-oriented syntax", manifest["blockers"])


if __name__ == "__main__":
    unittest.main()
