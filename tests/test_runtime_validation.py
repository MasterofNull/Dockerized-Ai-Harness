from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "validate_runtime_slice.py"


class RuntimeValidationTests(unittest.TestCase):
    def test_runtime_validation_reports_expected_services(self) -> None:
        result = subprocess.run(
            ["python3", str(SCRIPT)],
            cwd=REPO_ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(result.stdout)
        names = {item["name"] for item in payload["checks"]}
        self.assertIn("core-compose:postgres", names)
        self.assertIn("apps-compose:mindsdb", names)
        self.assertIn("apps-compose:open-webui", names)
        self.assertIn("apps-compose:dashboard", names)
        self.assertIn("apps-compose:health-monitor", names)
        self.assertIn("apps-compose:management-api", names)
        self.assertIn("apps-compose:llama-cpp", names)
        self.assertIn("apps-compose:embeddings", names)
        self.assertIn("apps-compose:aidb", names)
        self.assertIn("apps-compose:hybrid-coordinator", names)
        self.assertIn("runtime-contract:services/dashboard/server.py", names)
        self.assertIn("runtime-contract:config/open-webui.yaml", names)
        self.assertIn("runtime-contract:config/mindsdb.yaml", names)
        self.assertIn("runtime-contract:services/health-monitor/server.py", names)
        self.assertIn("runtime-contract:services/management-api/server.py", names)
        self.assertIn("runtime-contract:services/llama-cpp/Dockerfile", names)
        self.assertIn("docker-availability", names)

    def test_runtime_validation_is_blocked_without_docker(self) -> None:
        result = subprocess.run(
            ["python3", str(SCRIPT)],
            cwd=REPO_ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["promotion_decision"], "blocked")


if __name__ == "__main__":
    unittest.main()
