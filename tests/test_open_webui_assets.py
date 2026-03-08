from __future__ import annotations

import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class OpenWebUiAssetTests(unittest.TestCase):
    def test_open_webui_contract_is_pinned_and_localhost_first(self) -> None:
        payload = yaml.safe_load((REPO_ROOT / "config" / "open-webui.yaml").read_text(encoding="utf-8"))
        self.assertIn("@sha256:", payload["runtime"]["image"])
        self.assertEqual(payload["runtime"]["bind_host"], "127.0.0.1")

    def test_open_webui_manifest_points_to_contract(self) -> None:
        payload = yaml.safe_load((REPO_ROOT / "config" / "extraction" / "open-webui.yaml").read_text(encoding="utf-8"))
        standalone_files = payload["source_of_truth"]["standalone_files"]
        self.assertIn("config/open-webui.yaml", standalone_files)


if __name__ == "__main__":
    unittest.main()
