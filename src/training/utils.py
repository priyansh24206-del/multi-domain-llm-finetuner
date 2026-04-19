"""Training utility helpers."""
from __future__ import annotations

from pathlib import Path
import random
import numpy as np

from src.utils.helpers import load_yaml


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)


def read_training_params(path: Path | str) -> dict:
    return load_yaml(Path(path))
