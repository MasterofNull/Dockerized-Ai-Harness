#!/usr/bin/env python3
from __future__ import annotations

import json
import py_compile
import shutil
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]
CORE_COMPOSE = REPO_ROOT / "compose" / "docker-compose.core.yaml"
APPS_COMPOSE = REPO_ROOT / "compose" / "docker-compose.apps.yaml"


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str


def load_yaml(path: Path) -> dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def validate_compose_services() -> list[CheckResult]:
    core = load_yaml(CORE_COMPOSE)
    apps = load_yaml(APPS_COMPOSE)
    results = []

    core_services = core.get("services", {})
    app_services = apps.get("services", {})
    for service_name in ("postgres", "redis", "qdrant"):
        results.append(
            CheckResult(
                name=f"core-compose:{service_name}",
                ok=service_name in core_services,
                detail="declared in core compose" if service_name in core_services else "missing from core compose",
            )
        )
    for service_name in ("mindsdb", "open-webui", "dashboard", "health-monitor", "management-api", "llama-cpp", "embeddings", "aidb", "hybrid-coordinator"):
        results.append(
            CheckResult(
                name=f"apps-compose:{service_name}",
                ok=service_name in app_services,
                detail="declared in app compose" if service_name in app_services else "missing from app compose",
            )
        )
    return results


def validate_runtime_contracts() -> list[CheckResult]:
    results: list[CheckResult] = []
    for rel in (
        "config/extraction/mindsdb.yaml",
        "config/mindsdb.yaml",
        "config/extraction/open-webui.yaml",
        "config/open-webui.yaml",
        "services/dashboard/Dockerfile",
        "services/dashboard/server.py",
        "services/dashboard/requirements.txt",
        "services/dashboard/static/index.html",
        "config/extraction/dashboard.yaml",
        "config/dashboard.yaml",
        "services/health-monitor/Dockerfile",
        "services/health-monitor/server.py",
        "services/health-monitor/requirements.txt",
        "config/extraction/health-monitor.yaml",
        "config/health-monitor.yaml",
        "services/management-api/Dockerfile",
        "services/management-api/server.py",
        "services/management-api/requirements.txt",
        "config/extraction/management-api.yaml",
        "services/llama-cpp/Dockerfile",
        "services/llama-cpp/entrypoint.sh",
        "config/llama-cpp.yaml",
    ):
        path = REPO_ROOT / rel
        results.append(
            CheckResult(
                name=f"runtime-contract:{rel}",
                ok=path.exists(),
                detail="present" if path.exists() else "missing",
            )
        )
    return results


def validate_python_tree(service_dir: Path) -> list[CheckResult]:
    results: list[CheckResult] = []
    for path in sorted(service_dir.rglob("*.py")):
        try:
            py_compile.compile(str(path), doraise=True)
            results.append(CheckResult(name=f"py-compile:{path.relative_to(REPO_ROOT)}", ok=True, detail="compiled"))
        except py_compile.PyCompileError as exc:
            results.append(CheckResult(name=f"py-compile:{path.relative_to(REPO_ROOT)}", ok=False, detail=str(exc)))
    return results


def validate_docker_availability() -> CheckResult:
    docker = shutil.which("docker")
    if docker:
        return CheckResult(name="docker-availability", ok=True, detail=f"docker found at {docker}")
    return CheckResult(
        name="docker-availability",
        ok=False,
        detail="docker not installed in current environment; runtime container validation skipped",
    )


def build_report() -> dict[str, Any]:
    checks: list[CheckResult] = []
    checks.extend(validate_compose_services())
    checks.extend(validate_runtime_contracts())
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "dashboard"))
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "health-monitor"))
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "management-api"))
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "embeddings"))
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "aidb"))
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "hybrid-coordinator"))
    checks.extend(validate_python_tree(REPO_ROOT / "services" / "shared"))
    checks.append(validate_docker_availability())

    blockers = [c.detail for c in checks if not c.ok]
    return {
        "summary": {
            "total_checks": len(checks),
            "passed_checks": sum(1 for c in checks if c.ok),
            "failed_checks": sum(1 for c in checks if not c.ok),
        },
        "checks": [asdict(c) for c in checks],
        "runtime_blockers": blockers,
        "promotion_decision": "blocked" if blockers else "promote",
    }


def main() -> int:
    report = build_report()
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
