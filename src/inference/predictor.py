"""Prediction logic for domain-aware responses."""
from __future__ import annotations

from src.utils.constants import MAX_INPUT_CHARS


class Predictor:
    def __init__(self, model_name: str = "mock-model") -> None:
        self.model_name = model_name

    def predict(self, prompt: str, domain: str) -> str:
        clean = prompt.strip()
        if not clean:
            raise ValueError("prompt must not be empty")
        if len(clean) > MAX_INPUT_CHARS:
            raise ValueError("prompt exceeds MAX_INPUT_CHARS")
        return f"[{domain}] {clean}"
