"""Application configuration utilities."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


@dataclass(frozen=True)
class AppConfig:
    data_dir: Path = Path(os.getenv("DATA_DIR", "data"))
    output_dir: Path = Path(os.getenv("OUTPUT_DIR", "outputs"))
    model_name: str = os.getenv("MODEL_NAME", "meta-llama/Llama-2-7b-hf")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    max_new_tokens: int = int(os.getenv("MAX_NEW_TOKENS", "256"))
    temperature: float = float(os.getenv("TEMPERATURE", "0.2"))


def get_config() -> AppConfig:
    return AppConfig()
