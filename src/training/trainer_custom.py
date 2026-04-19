"""Custom lightweight trainer emulating LoRA fine-tuning workflow."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from statistics import mean

from src.training.callbacks import Callback
from src.utils.helpers import ensure_dir


@dataclass
class TrainerConfig:
    epochs: int = 2
    learning_rate: float = 2e-4
    output_dir: Path = Path("outputs")


class CustomLoRATrainer:
    def __init__(self, config: TrainerConfig, callbacks: list[Callback] | None = None) -> None:
        self.config = config
        self.callbacks = callbacks or []

    def train(self, tokenized_dataset: list[dict]) -> dict[str, float]:
        if not tokenized_dataset:
            raise ValueError("Training dataset cannot be empty")

        ensure_dir(self.config.output_dir)
        losses: list[float] = []
        for epoch in range(1, self.config.epochs + 1):
            epoch_loss = self._simulate_epoch_loss(tokenized_dataset, epoch)
            losses.append(epoch_loss)
            metrics = {"loss": epoch_loss}
            for callback in self.callbacks:
                callback.on_epoch_end(epoch, metrics)

        final_metrics = {"loss": mean(losses)}
        (self.config.output_dir / "metrics.json").write_text(str(final_metrics), encoding="utf-8")
        return final_metrics

    @staticmethod
    def _simulate_epoch_loss(dataset: list[dict], epoch: int) -> float:
        avg_tokens = sum(len(x.get("input_ids", [])) for x in dataset) / len(dataset)
        return max(0.01, 10.0 / (avg_tokens + epoch + 1))
