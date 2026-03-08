from __future__ import annotations

import py_compile
import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class DashboardAssetTests(unittest.TestCase):
    def test_dashboard_server_compiles(self) -> None:
        py_compile.compile(str(REPO_ROOT / "services" / "dashboard" / "server.py"), doraise=True)

    def test_dashboard_contract_uses_control_plane_data_sources(self) -> None:
        payload = yaml.safe_load((REPO_ROOT / "config" / "dashboard.yaml").read_text(encoding="utf-8"))
        sources = payload["data_sources"]
        self.assertIn("management-api:8787", sources["management_status_url"])
        self.assertIn("health-monitor:8095", sources["health_report_url"])

    def test_dashboard_html_targets_overview_api(self) -> None:
        html = (REPO_ROOT / "services" / "dashboard" / "static" / "index.html").read_text(encoding="utf-8")
        self.assertIn('fetch("/api/overview")', html)
        self.assertIn("Dockerized AI Harness", html)


if __name__ == "__main__":
    unittest.main()
