from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import uvicorn
import yaml
from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data if isinstance(data, dict) else {}


STATIC_ROOT = Path("/app/static")
CONFIG_PATH = Path(os.environ.get("DASHBOARD_CONFIG_PATH", "/stack/generated/config/dashboard.yaml"))
MANAGEMENT_API_STATUS_URL = os.environ.get("MANAGEMENT_API_STATUS_URL", "http://management-api:8787/v1/status")
MANAGEMENT_API_CONFIG_URL = os.environ.get("MANAGEMENT_API_CONFIG_URL", "http://management-api:8787/v1/config")
MANAGEMENT_API_AUTH_FILE = Path(os.environ.get("MANAGEMENT_API_AUTH_FILE", "/run/secrets/management_api_auth_value"))
HEALTH_MONITOR_REPORT_URL = os.environ.get("HEALTH_MONITOR_REPORT_URL", "http://health-monitor:8095/v1/report")
HEALTH_MONITOR_AUTH_FILE = Path(os.environ.get("HEALTH_MONITOR_AUTH_FILE", "/run/secrets/health_monitor_auth_value"))

app = FastAPI(title="Dockerized AI Harness Dashboard", version="0.1.0")


def read_secret(path: Path) -> str | None:
    if not path.exists():
        return None
    value = path.read_text(encoding="utf-8").strip()
    return value or None


def fetch_json(url: str, auth_file: Path | None = None) -> dict[str, Any]:
    headers: dict[str, str] = {}
    if auth_file is not None:
        auth_value = read_secret(auth_file)
        if auth_value:
            headers["X-API-Key"] = auth_value
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            payload = json.loads(response.read().decode("utf-8"))
            return payload if isinstance(payload, dict) else {}
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError):
        return {}


@app.get("/health")
def health() -> dict[str, Any]:
    return {"status": "ok", "service": "dashboard", "non_blocking": True}


@app.get("/api/overview")
def overview() -> JSONResponse:
    management_status = fetch_json(MANAGEMENT_API_STATUS_URL, MANAGEMENT_API_AUTH_FILE)
    management_config = fetch_json(MANAGEMENT_API_CONFIG_URL, MANAGEMENT_API_AUTH_FILE)
    health_report = fetch_json(HEALTH_MONITOR_REPORT_URL, HEALTH_MONITOR_AUTH_FILE)
    dashboard_config = load_yaml(CONFIG_PATH)
    return JSONResponse(
        {
            "title": dashboard_config.get("dashboard", {}).get("title", "Dockerized AI Harness"),
            "management_status": management_status,
            "management_config": management_config,
            "health_report": health_report,
            "dashboard_config": dashboard_config,
        }
    )


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_ROOT / "index.html")


def main() -> int:
    uvicorn.run(
        app,
        host=os.environ.get("DASHBOARD_HOST", "0.0.0.0"),
        port=int(os.environ.get("DASHBOARD_PORT", "8888")),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
