from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, Optional

from pydantic import BaseModel

from .config_loader import load_config


class EmbeddingsSettings(BaseModel):
    model: str = "BAAI/bge-small-en-v1.5"
    port: int = 8081
    max_input_length: int = 10000
    max_batch_size: int = 32
    request_timeout: int = 30
    model_load_retries: int = 3
    model_load_retry_delay: int = 5
    batch_max_size: int = 64
    batch_max_latency_ms: int = 25
    batch_queue_max: int = 1024
    api_key_file: Optional[str] = None

    @classmethod
    def load(cls, env_var: str = "EMBEDDINGS_CONFIG") -> "EmbeddingsSettings":
        config_path = Path(os.getenv(env_var, "/app/config/config.yaml"))
        raw = load_config(config_path)
        embeddings_cfg: Dict[str, Any] = dict(raw.get("embeddings", {}) or {})
        security_cfg = raw.get("security", {}) or {}
        batch_cfg = embeddings_cfg.pop("batch", {}) or {}
        embeddings_cfg.setdefault("batch_max_size", batch_cfg.get("max_size", cls().batch_max_size))
        embeddings_cfg.setdefault("batch_max_latency_ms", batch_cfg.get("max_latency_ms", cls().batch_max_latency_ms))
        embeddings_cfg.setdefault("batch_queue_max", batch_cfg.get("queue_max", cls().batch_queue_max))
        embeddings_cfg.setdefault("api_key_file", security_cfg.get("api_key_file"))
        return cls(**embeddings_cfg)
