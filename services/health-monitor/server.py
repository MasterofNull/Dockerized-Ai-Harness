from __future__ import annotations

import json
import os
import socket
import time
import urllib.error
import urllib.request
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


STACK_ROOT = Path(os.environ.get("AIH_STACK_ROOT", "/stack")).expanduser()
DATA_ROOT = Path("/data")
STATE_PATH = DATA_ROOT / "remediation-state.json"
AUTH_FILE = Path(os.environ.get("HEALTH_MONITOR_AUTH_FILE", "/run/secrets/health_monitor_auth_value"))
MANAGEMENT_AUTH_FILE = Path(os.environ.get("MANAGEMENT_API_AUTH_FILE", "/run/secrets/management_api_auth_value"))
CONFIG_PATH = Path(os.environ.get("HEALTH_MONITOR_CONFIG_PATH", "/stack/generated/config/health-monitor.yaml"))
MANAGEMENT_API_STATUS_URL = os.environ.get("MANAGEMENT_API_STATUS_URL", "http://management-api:8787/v1/status")
MANAGEMENT_API_HEALTH_URL = os.environ.get("MANAGEMENT_API_HEALTH_URL", "http://management-api:8787/health")
RETRY_LIMIT = int(os.environ.get("HEALTH_MONITOR_RETRY_LIMIT", "3"))
COOLDOWN_SECONDS = int(os.environ.get("HEALTH_MONITOR_COOLDOWN_SECONDS", "30"))

app = FastAPI(title="Dockerized AI Harness Health Monitor", version="0.1.0")


def read_secret(path: Path) -> str | None:
    if not path.exists():
        return None
    value = path.read_text(encoding="utf-8").strip()
    return value or None


def require_auth(request: Request) -> None:
    expected = read_secret(AUTH_FILE)
    if not expected:
        raise HTTPException(status_code=503, detail="health monitor auth material unavailable")
    presented = request.headers.get("X-API-Key") or request.headers.get("Authorization", "")
    if presented.startswith("Bearer "):
        presented = presented.split(" ", 1)[1]
    if presented != expected:
        raise HTTPException(status_code=401, detail="unauthorized")


def load_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        return {"services": {}}
    data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {"services": {}}
    if not isinstance(data.get("services"), dict):
        data["services"] = {}
    return data


def save_state(payload: dict[str, Any]) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def http_probe(url: str, headers: dict[str, str] | None = None) -> dict[str, Any]:
    request = urllib.request.Request(url, headers=headers or {})
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
            return {"ok": 200 <= response.status < 400, "status_code": response.status, "response_time_ms": elapsed_ms}
    except urllib.error.HTTPError as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {"ok": False, "status_code": exc.code, "response_time_ms": elapsed_ms, "error": str(exc)}
    except Exception as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {"ok": False, "response_time_ms": elapsed_ms, "error": str(exc)}


def tcp_probe(host: str, port: int) -> dict[str, Any]:
    started = time.perf_counter()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)
    try:
        sock.connect((host, port))
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {"ok": True, "response_time_ms": elapsed_ms}
    except Exception as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {"ok": False, "response_time_ms": elapsed_ms, "error": str(exc)}
    finally:
        sock.close()


def build_service_registry() -> list[dict[str, Any]]:
    config = load_yaml(CONFIG_PATH)
    services = config.get("services", [])
    return services if isinstance(services, list) else []


def plan_remediation(service_id: str, ok: bool) -> dict[str, Any]:
    state = load_state()
    service_state = state["services"].setdefault(service_id, {"attempts": 0, "last_failure_epoch": 0})
    now = int(time.time())

    if ok:
      service_state["attempts"] = 0
      service_state["last_failure_epoch"] = 0
      save_state(state)
      return {"action": "none", "reason": "service healthy", "retry_limit": RETRY_LIMIT}

    service_state["attempts"] += 1
    remaining = max(RETRY_LIMIT - service_state["attempts"], 0)
    last_failure = int(service_state.get("last_failure_epoch", 0))
    in_cooldown = last_failure > 0 and (now - last_failure) < COOLDOWN_SECONDS

    if service_state["attempts"] > RETRY_LIMIT:
        action = "escalate"
        error_code = "HM-RETRY-LIMIT"
    elif in_cooldown:
        action = "cooldown"
        error_code = "HM-COOLDOWN"
    else:
        action = "retry_probe"
        error_code = "HM-RETRY"
        service_state["last_failure_epoch"] = now

    save_state(state)
    return {
        "action": action,
        "error_code": error_code,
        "attempts": service_state["attempts"],
        "remaining_retries": remaining,
        "cooldown_seconds": COOLDOWN_SECONDS,
    }


def check_service(service: dict[str, Any]) -> dict[str, Any]:
    service_id = str(service.get("id", "unknown"))
    probe_type = service.get("probe", "http")
    if probe_type == "tcp":
        result = tcp_probe(str(service["host"]), int(service["port"]))
    elif probe_type == "management-status":
        headers = {}
        auth_value = read_secret(MANAGEMENT_AUTH_FILE)
        if auth_value:
            headers["X-API-Key"] = auth_value
        result = http_probe(MANAGEMENT_API_STATUS_URL, headers=headers)
    else:
        result = http_probe(str(service["url"]))

    remediation = plan_remediation(service_id, bool(result.get("ok")))
    status = "online" if result.get("ok") else "offline"
    if not result.get("ok") and remediation["action"] == "cooldown":
        status = "degraded"

    return {
        "service": service_id,
        "name": service.get("name", service_id),
        "status": status,
        "probe": probe_type,
        "response_time_ms": result.get("response_time_ms"),
        "status_code": result.get("status_code"),
        "error": result.get("error"),
        "remediation": remediation,
    }


def build_report() -> dict[str, Any]:
    services = [check_service(service) for service in build_service_registry()]
    online = sum(1 for service in services if service["status"] == "online")
    degraded = sum(1 for service in services if service["status"] == "degraded")
    offline = sum(1 for service in services if service["status"] == "offline")
    return {
        "service_count": len(services),
        "online": online,
        "degraded": degraded,
        "offline": offline,
        "retry_limit": RETRY_LIMIT,
        "cooldown_seconds": COOLDOWN_SECONDS,
        "services": services,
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
def health() -> dict[str, Any]:
    management = http_probe(MANAGEMENT_API_HEALTH_URL)
    return {
        "status": "ok" if management.get("ok") else "degraded",
        "service": "health_monitor",
        "auth_required": True,
        "management_api_reachable": bool(management.get("ok")),
        "retry_limit": RETRY_LIMIT,
        "cooldown_seconds": COOLDOWN_SECONDS,
    }


@app.get("/v1/report")
def report() -> dict[str, Any]:
    return build_report()


@app.get("/v1/remediation")
def remediation() -> dict[str, Any]:
    report = build_report()
    return {
        "actions_required": [service for service in report["services"] if service["remediation"]["action"] != "none"],
        "policy": {
            "retry_limit": RETRY_LIMIT,
            "cooldown_seconds": COOLDOWN_SECONDS,
            "escalation_error_code": "HM-RETRY-LIMIT",
        },
    }


def main() -> int:
    uvicorn.run(
        app,
        host=os.environ.get("HEALTH_MONITOR_HOST", "0.0.0.0"),
        port=int(os.environ.get("HEALTH_MONITOR_PORT", "8095")),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
