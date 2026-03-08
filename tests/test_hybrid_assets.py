from __future__ import annotations

import py_compile
import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class HybridAssetTests(unittest.TestCase):
    def test_hybrid_compose_service_declared(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["hybrid-coordinator"]
        self.assertEqual(service["build"]["dockerfile"], "services/hybrid-coordinator/Dockerfile")
        self.assertIn("QDRANT_URL", service["environment"])

    def test_hybrid_core_files_compile(self) -> None:
        for rel in [
            "services/hybrid-coordinator/server.py",
            "services/hybrid-coordinator/config.py",
            "services/hybrid-coordinator/metrics.py",
            "services/hybrid-coordinator/http_server.py",
        ]:
            py_compile.compile(str(REPO_ROOT / rel), doraise=True)


if __name__ == "__main__":
    unittest.main()
