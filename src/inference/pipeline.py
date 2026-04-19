"""High-level inference pipeline."""
from __future__ import annotations

from src.inference.model_loader import load_model
from src.inference.predictor import Predictor


class InferencePipeline:
    def __init__(self, model_name: str) -> None:
        self.loaded_model = load_model(model_name)
        self.predictor = Predictor(model_name=model_name)

    def run(self, prompt: str, domain: str) -> dict[str, str]:
        response = self.predictor.predict(prompt=prompt, domain=domain)
        return {
            "model": self.loaded_model.name,
            "backend": self.loaded_model.backend,
            "domain": domain,
            "response": response,
        }
