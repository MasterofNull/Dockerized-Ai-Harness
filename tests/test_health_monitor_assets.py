from __future__ import annotations

import py_compile
import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class HealthMonitorAssetTests(unittest.TestCase):
    def test_health_monitor_server_compiles(self) -> None:
        py_compile.compile(str(REPO_ROOT / "services" / "health-monitor" / "server.py"), doraise=True)

    def test_health_monitor_contract_lists_core_services(self) -> None:
        payload = yaml.safe_load((REPO_ROOT / "config" / "health-monitor.yaml").read_text(encoding="utf-8"))
        services = {service["id"] for service in payload["services"]}
        self.assertIn("management_api", services)
        self.assertIn("postgres", services)
        self.assertIn("hybrid_coordinator", services)

    def test_health_monitor_manifest_points_to_runtime_files(self) -> None:
        payload = yaml.safe_load((REPO_ROOT / "config" / "extraction" / "health-monitor.yaml").read_text(encoding="utf-8"))
        standalone_files = payload["source_of_truth"]["standalone_files"]
        self.assertIn("services/health-monitor/server.py", standalone_files)
        self.assertIn("config/health-monitor.yaml", standalone_files)


if __name__ == "__main__":
    unittest.main()
