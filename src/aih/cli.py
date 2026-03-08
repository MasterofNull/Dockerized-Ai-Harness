from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .bootstrap import bootstrap_stack
from .config import load_yaml
from .paths import StackPaths
from .status import stack_status


COMMANDS = (
    "bootstrap",
    "start",
    "stop",
    "status",
    "repair",
    "update",
    "backup",
    "restore",
    "uninstall",
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aih",
        description="Standalone AI harness management CLI",
    )
    parser.add_argument(
        "--config",
        default="config/stack.yaml",
        help="Path to the stack source-of-truth YAML",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in COMMANDS:
        subparsers.add_parser(command)
    return parser


def render_text(command: str, config_path: Path, paths: StackPaths, config: dict[str, object]) -> str:
    services = config.get("services", {})
    profiles = config.get("profiles", {})
    lines = [
        f"command: {command}",
        f"config: {config_path}",
        f"stack_root: {paths.root}",
        f"services_declared: {len(services) if isinstance(services, dict) else 0}",
        f"profiles_declared: {len(profiles) if isinstance(profiles, dict) else 0}",
        "status: skeleton-only",
        "next_step: implement command behavior against the declarative control plane",
    ]
    return "\n".join(lines)


def render_json(command: str, config_path: Path, paths: StackPaths, config: dict[str, object]) -> str:
    payload = {
        "command": command,
        "config": str(config_path),
        "stack_root": str(paths.root),
        "paths": paths.as_dict(),
        "services_declared": len(config.get("services", {})) if isinstance(config.get("services"), dict) else 0,
        "profiles_declared": len(config.get("profiles", {})) if isinstance(config.get("profiles"), dict) else 0,
        "status": "skeleton-only",
        "next_step": "implement command behavior against the declarative control plane",
    }
    return json.dumps(payload, indent=2, sort_keys=True)


def load_migration() -> dict[str, object]:
    return load_yaml(Path("config/migration.yaml"))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    config_path = Path(args.config)
    config = load_yaml(config_path)
    migration = load_migration()
    paths = StackPaths.from_env()

    if args.command == "bootstrap":
        payload = bootstrap_stack(paths, config_path, migration)
        if args.format == "json":
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            print("\n".join([
                "command: bootstrap",
                f"stack_root: {paths.root}",
                "status: initialized",
                f"generated_compose: {payload['generated_assets']['compose']}",
                f"generated_env: {payload['generated_assets']['env_example']}",
            ]))
        return 0

    if args.command == "status":
        status = stack_status(paths, migration)
        status.update({
            "command": "status",
            "config": str(config_path),
            "stack_root": str(paths.root),
        })
        if args.format == "json":
            print(json.dumps(status, indent=2, sort_keys=True))
        else:
            print("\n".join([
                "command: status",
                f"stack_root: {paths.root}",
                f"stack_root_exists: {status['stack_root_exists']}",
                f"generated_core_compose_exists: {status['generated_core_compose_exists']}",
                f"ready_services: {', '.join(status['ready_services']) or 'none'}",
                "extracted_services_pending_validation: "
                f"{', '.join(status['extracted_services_pending_validation']) or 'none'}",
                f"pending_services: {', '.join(status['pending_services']) or 'none'}",
            ]))
        return 0

    if args.format == "json":
        print(render_json(args.command, config_path, paths, config))
    else:
        print(render_text(args.command, config_path, paths, config))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
