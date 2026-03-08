from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
CLI = REPO_ROOT / "scripts" / "aih"


class BootstrapTests(unittest.TestCase):
    def test_bootstrap_materializes_stack_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["AIH_STACK_ROOT"] = tmp
            result = subprocess.run(
                [str(CLI), "--format", "json", "bootstrap"],
                cwd=REPO_ROOT,
                env=env,
                check=True,
                capture_output=True,
                text=True,
            )
            payload = json.loads(result.stdout)
            self.assertEqual(payload["stack_root"], tmp)
            self.assertTrue((Path(tmp) / "generated" / "compose" / "docker-compose.core.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "compose" / "docker-compose.apps.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "env" / "stack.env.example").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "llama-cpp.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "health-monitor.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "dashboard.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "open-webui.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "mindsdb.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "stack.yaml").exists())
            self.assertTrue((Path(tmp) / "generated" / "config" / "migration.yaml").exists())
            self.assertTrue((Path(tmp) / "state" / "bootstrap.json").exists())

    def test_status_reports_ready_services(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["AIH_STACK_ROOT"] = tmp
            result = subprocess.run(
                [str(CLI), "--format", "json", "status"],
                cwd=REPO_ROOT,
                env=env,
                check=True,
                capture_output=True,
                text=True,
            )
            payload = json.loads(result.stdout)
            self.assertIn("postgres", payload["ready_services"])
            self.assertIn("mindsdb", payload["extracted_services_pending_validation"])
            self.assertIn("open_webui", payload["extracted_services_pending_validation"])
            self.assertIn("dashboard", payload["extracted_services_pending_validation"])
            self.assertIn("health_monitor", payload["extracted_services_pending_validation"])
            self.assertIn("management_api", payload["extracted_services_pending_validation"])
            self.assertIn("llama_cpp", payload["extracted_services_pending_validation"])
            self.assertIn("embeddings", payload["ready_services"])
            self.assertIn("aidb", payload["extracted_services_pending_validation"])
            self.assertIn("hybrid_coordinator", payload["extracted_services_pending_validation"])


if __name__ == "__main__":
    unittest.main()
