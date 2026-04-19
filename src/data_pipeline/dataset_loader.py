"""Dataset loading for multi-domain training."""
from __future__ import annotations

from pathlib import Path
import json
from typing import Any

from src.data_pipeline.domain_datasets import DOMAIN_DATASETS, get_supported_domains


class DatasetLoader:
    def __init__(self, data_dir: Path | str = "data/raw") -> None:
        self.data_dir = Path(data_dir)

    def load_domain_dataset(self, domain: str) -> list[dict[str, str]]:
        if domain not in DOMAIN_DATASETS:
            raise ValueError(f"Unsupported domain '{domain}'. Supported: {get_supported_domains()}")

        dataset_path = self.data_dir / f"{domain}.jsonl"
        if dataset_path.exists():
            return self._read_jsonl(dataset_path)

        return DOMAIN_DATASETS[domain].sample_pairs

    @staticmethod
    def _read_jsonl(path: Path) -> list[dict[str, str]]:
        records: list[dict[str, str]] = []
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                row: Any = json.loads(line)
                if not isinstance(row, dict) or "input" not in row or "output" not in row:
                    raise ValueError(f"Invalid record in {path}: {row}")
                records.append({"input": str(row["input"]), "output": str(row["output"])})
        return records
