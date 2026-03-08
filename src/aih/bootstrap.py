from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from .paths import StackPaths


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def ensure_stack_root(paths: StackPaths) -> None:
    for path in (
        paths.root,
        paths.config,
        paths.generated,
        paths.state,
        paths.logs,
        paths.audit,
        paths.data,
        paths.models,
        paths.secrets,
        paths.certs,
        paths.backups,
    ):
        path.mkdir(parents=True, exist_ok=True)


def write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def materialize_runtime_assets(paths: StackPaths) -> dict[str, str]:
    root = repo_root()
    compose_src = root / "compose" / "docker-compose.core.yaml"
    apps_compose_src = root / "compose" / "docker-compose.apps.yaml"
    env_src = root / "config" / "stack.env.example"
    llama_contract_src = root / "config" / "llama-cpp.yaml"
    health_monitor_src = root / "config" / "health-monitor.yaml"
    dashboard_src = root / "config" / "dashboard.yaml"
    open_webui_src = root / "config" / "open-webui.yaml"
    mindsdb_src = root / "config" / "mindsdb.yaml"
    stack_config_src = root / "config" / "stack.yaml"
    migration_src = root / "config" / "migration.yaml"

    compose_dest = paths.generated / "compose" / "docker-compose.core.yaml"
    apps_compose_dest = paths.generated / "compose" / "docker-compose.apps.yaml"
    env_dest = paths.generated / "env" / "stack.env.example"
    llama_contract_dest = paths.generated / "config" / "llama-cpp.yaml"
    health_monitor_dest = paths.generated / "config" / "health-monitor.yaml"
    dashboard_dest = paths.generated / "config" / "dashboard.yaml"
    open_webui_dest = paths.generated / "config" / "open-webui.yaml"
    mindsdb_dest = paths.generated / "config" / "mindsdb.yaml"
    stack_config_dest = paths.generated / "config" / "stack.yaml"
    migration_dest = paths.generated / "config" / "migration.yaml"

    compose_dest.parent.mkdir(parents=True, exist_ok=True)
    env_dest.parent.mkdir(parents=True, exist_ok=True)
    llama_contract_dest.parent.mkdir(parents=True, exist_ok=True)

    shutil.copyfile(compose_src, compose_dest)
    shutil.copyfile(apps_compose_src, apps_compose_dest)
    shutil.copyfile(env_src, env_dest)
    shutil.copyfile(llama_contract_src, llama_contract_dest)
    shutil.copyfile(health_monitor_src, health_monitor_dest)
    shutil.copyfile(dashboard_src, dashboard_dest)
    shutil.copyfile(open_webui_src, open_webui_dest)
    shutil.copyfile(mindsdb_src, mindsdb_dest)
    shutil.copyfile(stack_config_src, stack_config_dest)
    shutil.copyfile(migration_src, migration_dest)

    return {
        "compose": str(compose_dest),
        "apps_compose": str(apps_compose_dest),
        "env_example": str(env_dest),
        "llama_contract": str(llama_contract_dest),
        "health_monitor_contract": str(health_monitor_dest),
        "dashboard_contract": str(dashboard_dest),
        "open_webui_contract": str(open_webui_dest),
        "mindsdb_contract": str(mindsdb_dest),
        "stack_config": str(stack_config_dest),
        "migration": str(migration_dest),
    }


def bootstrap_stack(paths: StackPaths, config_path: Path, migration: dict[str, object]) -> dict[str, object]:
    ensure_stack_root(paths)
    assets = materialize_runtime_assets(paths)
    payload = {
        "bootstrapped_at": utc_now(),
        "config_path": str(config_path),
        "stack_root": str(paths.root),
        "generated_assets": assets,
        "migration": migration,
    }
    write_json(paths.state / "bootstrap.json", payload)
    write_json(paths.state / "last-known-good.json", payload)
    return payload
