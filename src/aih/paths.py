from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


DEFAULT_STACK_ROOT = Path.home() / ".local" / "share" / "dockerized-ai-harness"


@dataclass(frozen=True)
class StackPaths:
    root: Path
    config: Path
    generated: Path
    state: Path
    logs: Path
    audit: Path
    data: Path
    models: Path
    secrets: Path
    certs: Path
    backups: Path

    @classmethod
    def from_env(cls) -> "StackPaths":
        root = Path(os.environ.get("AIH_STACK_ROOT", DEFAULT_STACK_ROOT)).expanduser()
        return cls(
            root=root,
            config=root / "config",
            generated=root / "generated",
            state=root / "state",
            logs=root / "logs",
            audit=root / "logs" / "audit",
            data=root / "data",
            models=root / "models",
            secrets=root / "secrets",
            certs=root / "certs",
            backups=root / "backups",
        )

    def as_dict(self) -> dict[str, str]:
        return {
            "root": str(self.root),
            "config": str(self.config),
            "generated": str(self.generated),
            "state": str(self.state),
            "logs": str(self.logs),
            "audit": str(self.audit),
            "data": str(self.data),
            "models": str(self.models),
            "secrets": str(self.secrets),
            "certs": str(self.certs),
            "backups": str(self.backups),
        }
