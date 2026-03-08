from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import uvicorn
import yaml
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"expected mapping in {path}")
    return data


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"expected object in {path}")
    return data


STACK_ROOT = Path(os.environ.get("AIH_STACK_ROOT", "/stack")).expanduser()
STATE_ROOT = STACK_ROOT / "state"
GENERATED_ROOT = STACK_ROOT / "generated"
CONFIG_PATH = Path(os.environ.get("MANAGEMENT_CONFIG_PATH", "/stack/config/stack.yaml"))
MIGRATION_PATH = Path(os.environ.get("MANAGEMENT_MIGRATION_PATH", "/stack/config/migration.yaml"))
AUTH_FILE = Path(os.environ.get("MANAGEMENT_API_AUTH_FILE", "/run/secrets/management_api_auth_value"))
TLS_ENABLED = os.environ.get("MANAGEMENT_TLS_ENABLED", "false").lower() == "true"
TLS_CERT_FILE = Path(os.environ.get("MANAGEMENT_TLS_CERT_FILE", "/run/certs/localhost.pem"))
TLS_KEY_FILE = Path(os.environ.get("MANAGEMENT_TLS_KEY_FILE", "/run/certs/localhost-key.pem"))

app = FastAPI(title="Dockerized AI Harness Management API", version="0.1.0")


def read_auth_value() -> str | None:
    if not AUTH_FILE.exists():
        return None
    value = AUTH_FILE.read_text(encoding="utf-8").strip()
    return value or None


def require_auth(request: Request) -> None:
    expected = read_auth_value()
    if not expected:
        raise HTTPException(status_code=503, detail="management auth material unavailable")
    presented = request.headers.get("X-API-Key") or request.headers.get("Authorization", "")
    if presented.startswith("Bearer "):
        presented = presented.split(" ", 1)[1]
    if presented != expected:
        raise HTTPException(status_code=401, detail="unauthorized")


def build_status_payload() -> dict[str, Any]:
    migration = load_yaml(MIGRATION_PATH)
    bootstrap_state = load_json(STATE_ROOT / "bootstrap.json")
    return {
        "stack_root": str(STACK_ROOT),
        "bootstrap_state_exists": bool(bootstrap_state),
        "generated_assets": bootstrap_state.get("generated_assets", {}),
        "ready_services": migration.get("ready_services", []),
        "extracted_services_pending_validation": migration.get("extracted_services_pending_validation", []),
        "pending_services": migration.get("pending_services", []),
    }


@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    if request.url.path == "/health":
        return await call_next(request)
    try:
        require_auth(request)
    except HTTPException as exc:
        return JSONResponse({"error": exc.detail}, status_code=exc.status_code)
    return await call_next(request)


@app.get("/health")
def health() -> dict[str, object]:
    tls_active = TLS_ENABLED and TLS_CERT_FILE.exists() and TLS_KEY_FILE.exists()
    return {
        "status": "ok",
        "service": "management_api",
        "auth_required": True,
        "localhost_only": True,
        "tls_configured": tls_active,
    }


@app.get("/v1/status")
def status() -> dict[str, Any]:
    return build_status_payload()


@app.get("/v1/config")
def config_view() -> dict[str, Any]:
    return {
        "stack": load_yaml(CONFIG_PATH).get("stack", {}),
        "profiles": load_yaml(CONFIG_PATH).get("profiles", {}),
    }


def main() -> int:
    tls_active = TLS_ENABLED and TLS_CERT_FILE.exists() and TLS_KEY_FILE.exists()
    kwargs: dict[str, Any] = {
        "app": app,
        "host": os.environ.get("MANAGEMENT_API_HOST", "0.0.0.0"),
        "port": int(os.environ.get("MANAGEMENT_API_PORT", "8787")),
    }
    if tls_active:
        kwargs["ssl_certfile"] = str(TLS_CERT_FILE)
        kwargs["ssl_keyfile"] = str(TLS_KEY_FILE)
    uvicorn.run(**kwargs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
