"""Generate starter multi-domain datasets to disk."""
from __future__ import annotations

from pathlib import Path
import json

from src.data_pipeline.domain_datasets import DOMAIN_DATASETS
from src.utils.helpers import ensure_dir


def download_datasets(output_dir: Path | str = "data/raw") -> None:
    out = Path(output_dir)
    ensure_dir(out)

    for domain, cfg in DOMAIN_DATASETS.items():
        path = out / f"{domain}.jsonl"
        with path.open("w", encoding="utf-8") as f:
            for row in cfg.sample_pairs:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    download_datasets()
    print("Datasets prepared in data/raw")
