from __future__ import annotations

import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class ComposeAssetTests(unittest.TestCase):
    def test_apps_compose_declares_embeddings_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["embeddings"]
        self.assertEqual(service["build"]["dockerfile"], "services/embeddings/Dockerfile")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/data/embeddings:/data", service["volumes"])


if __name__ == "__main__":
    unittest.main()
