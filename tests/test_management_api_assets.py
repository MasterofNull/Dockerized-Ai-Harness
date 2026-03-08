from __future__ import annotations

import py_compile
import unittest
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]


class ManagementApiAssetTests(unittest.TestCase):
    def test_management_api_server_compiles(self) -> None:
        py_compile.compile(str(REPO_ROOT / "services" / "management-api" / "server.py"), doraise=True)

    def test_management_api_manifest_points_to_runtime_files(self) -> None:
        payload = yaml.safe_load((REPO_ROOT / "config" / "extraction" / "management-api.yaml").read_text(encoding="utf-8"))
        standalone_files = payload["source_of_truth"]["standalone_files"]
        self.assertIn("services/management-api/server.py", standalone_files)
        self.assertIn("docs/migration/management-api-runtime-contract.md", standalone_files)


if __name__ == "__main__":
    unittest.main()
