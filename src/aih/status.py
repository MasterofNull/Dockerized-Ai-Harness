from __future__ import annotations

from pathlib import Path
from typing import Any

from .paths import StackPaths


def stack_status(paths: StackPaths, migration: dict[str, Any]) -> dict[str, Any]:
    ready = migration.get("ready_services", [])
    extracted = migration.get("extracted_services_pending_validation", [])
    pending = migration.get("pending_services", [])
    bootstrap_state = paths.state / "bootstrap.json"
    compose_path = paths.generated / "compose" / "docker-compose.core.yaml"
    apps_compose_path = paths.generated / "compose" / "docker-compose.apps.yaml"
    env_path = paths.generated / "env" / "stack.env.example"
    llama_contract_path = paths.generated / "config" / "llama-cpp.yaml"
    health_monitor_contract_path = paths.generated / "config" / "health-monitor.yaml"
    dashboard_contract_path = paths.generated / "config" / "dashboard.yaml"
    open_webui_contract_path = paths.generated / "config" / "open-webui.yaml"
    mindsdb_contract_path = paths.generated / "config" / "mindsdb.yaml"

    return {
        "stack_root_exists": paths.root.exists(),
        "bootstrap_state_exists": bootstrap_state.exists(),
        "generated_core_compose_exists": compose_path.exists(),
        "generated_apps_compose_exists": apps_compose_path.exists(),
        "generated_env_exists": env_path.exists(),
        "generated_llama_contract_exists": llama_contract_path.exists(),
        "generated_health_monitor_contract_exists": health_monitor_contract_path.exists(),
        "generated_dashboard_contract_exists": dashboard_contract_path.exists(),
        "generated_open_webui_contract_exists": open_webui_contract_path.exists(),
        "generated_mindsdb_contract_exists": mindsdb_contract_path.exists(),
        "ready_services": ready if isinstance(ready, list) else [],
        "extracted_services_pending_validation": extracted if isinstance(extracted, list) else [],
        "pending_services": pending if isinstance(pending, list) else [],
    }
