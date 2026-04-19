"""Backend configuration."""
from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class BackendConfig:
    host: str = os.getenv("API_HOST", "0.0.0.0")
    port: int = int(os.getenv("API_PORT", "8000"))
    model_name: str = os.getenv("MODEL_NAME", "meta-llama/Llama-2-7b-hf")
    allowed_origins: tuple[str, ...] = tuple(
        origin.strip() for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",") if origin.strip()
    )


settings = BackendConfig()
