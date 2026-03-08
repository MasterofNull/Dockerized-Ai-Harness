from __future__ import annotations

import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]


class ComposeAssetTests(unittest.TestCase):
    def test_apps_compose_declares_mindsdb_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["mindsdb"]
        self.assertIn("docker.io/mindsdb/mindsdb@", service["image"])
        self.assertEqual(service["environment"]["MINDSDB_STORAGE_DIR"], "/root/mindsdb_storage")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/data/mindsdb:/root/mindsdb_storage", service["volumes"])

    def test_apps_compose_declares_open_webui_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["open-webui"]
        self.assertIn("ghcr.io/open-webui/open-webui@", service["image"])
        self.assertEqual(service["environment"]["OPENAI_API_BASE_URL"], "http://llama-cpp:8080/v1")
        self.assertEqual(service["environment"]["OPENAI_API_KEY"], "${OPEN_WEBUI_API_TOKEN:-local}")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/data/open-webui:/app/backend/data", service["volumes"])

    def test_apps_compose_declares_dashboard_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["dashboard"]
        self.assertEqual(service["build"]["dockerfile"], "services/dashboard/Dockerfile")
        self.assertEqual(service["environment"]["DASHBOARD_CONFIG_PATH"], "/stack/generated/config/dashboard.yaml")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/generated:/stack/generated:ro", service["volumes"])

    def test_apps_compose_declares_health_monitor_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["health-monitor"]
        self.assertEqual(service["build"]["dockerfile"], "services/health-monitor/Dockerfile")
        self.assertEqual(service["environment"]["HEALTH_MONITOR_CONFIG_PATH"], "/stack/generated/config/health-monitor.yaml")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/data/health-monitor:/data", service["volumes"])

    def test_apps_compose_declares_management_api_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["management-api"]
        self.assertEqual(service["build"]["dockerfile"], "services/management-api/Dockerfile")
        self.assertEqual(service["environment"]["MANAGEMENT_API_AUTH_FILE"], "/run/secrets/management_api_auth_value")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/state:/stack/state:ro", service["volumes"])

    def test_apps_compose_declares_llama_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["llama-cpp"]
        self.assertEqual(service["build"]["dockerfile"], "services/llama-cpp/Dockerfile")
        self.assertEqual(service["environment"]["LLAMA_MODEL_ID"], "${LLAMA_MODEL_ID:-qwen2.5-coder-7b}")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/models/llama-cpp:/models", service["volumes"])

    def test_apps_compose_declares_embeddings_service(self) -> None:
        compose_path = REPO_ROOT / "compose" / "docker-compose.apps.yaml"
        data = yaml.safe_load(compose_path.read_text(encoding="utf-8"))
        service = data["services"]["embeddings"]
        self.assertEqual(service["build"]["dockerfile"], "services/embeddings/Dockerfile")
        self.assertIn("${AIH_STACK_ROOT:?set AIH_STACK_ROOT}/data/embeddings:/data", service["volumes"])


if __name__ == "__main__":
    unittest.main()
