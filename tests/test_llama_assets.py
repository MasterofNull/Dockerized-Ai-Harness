from __future__ import annotations

import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class LlamaAssetTests(unittest.TestCase):
    def test_llama_contract_has_default_model(self) -> None:
        contract_path = REPO_ROOT / "config" / "llama-cpp.yaml"
        payload = yaml.safe_load(contract_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["model_selection"]["default_chat_model"], "qwen2.5-coder-7b")
        self.assertIn("qwen2.5-coder-14b", payload["models"])

    def test_llama_extraction_manifest_points_to_runtime_files(self) -> None:
        manifest_path = REPO_ROOT / "config" / "extraction" / "llama-cpp.yaml"
        payload = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        standalone_files = payload["source_of_truth"]["standalone_files"]
        self.assertIn("services/llama-cpp/Dockerfile", standalone_files)
        self.assertIn("config/llama-cpp.yaml", standalone_files)


if __name__ == "__main__":
    unittest.main()
