from __future__ import annotations

import py_compile
import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class AidbAssetTests(unittest.TestCase):
    def test_aidb_compose_service_declared(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["aidb"]
        self.assertEqual(service["build"]["dockerfile"], "services/aidb/Dockerfile")
        self.assertIn("AIDB_POSTGRES_HOST", service["environment"])

    def test_aidb_core_files_compile(self) -> None:
        for rel in [
            "services/aidb/server.py",
            "services/aidb/settings_loader.py",
            "services/aidb/health_check.py",
            "services/aidb/issue_tracker.py",
        ]:
            py_compile.compile(str(REPO_ROOT / rel), doraise=True)


if __name__ == "__main__":
    unittest.main()
