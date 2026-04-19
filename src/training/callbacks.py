"""Training callback hooks."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Callback(Protocol):
    def on_epoch_end(self, epoch: int, metrics: dict[str, float]) -> None: ...


@dataclass
class LoggingCallback:
    def on_epoch_end(self, epoch: int, metrics: dict[str, float]) -> None:
        print(f"epoch={epoch} metrics={metrics}")
