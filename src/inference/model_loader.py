"""Model loading with graceful fallback for constrained environments."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LoadedModel:
    name: str
    backend: str


def load_model(model_name: str) -> LoadedModel:
    try:
        import transformers  # type: ignore # noqa: F401
        backend = "transformers"
    except Exception:
        backend = "mock"
    return LoadedModel(name=model_name, backend=backend)
