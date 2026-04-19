"""Main training entrypoint for domain-specific fine-tuning."""
from __future__ import annotations

import argparse
from pathlib import Path

from src.data_pipeline.dataset_loader import DatasetLoader
from src.data_pipeline.preprocessor import DataPreprocessor
from src.training.callbacks import LoggingCallback
from src.training.trainer_custom import CustomLoRATrainer, TrainerConfig
from src.training.utils import read_training_params, set_seed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train a multi-domain LLM adapter")
    parser.add_argument("--domain", required=True, help="Target domain")
    parser.add_argument("--config", default="configs/training_params.yaml", help="Training config path")
    parser.add_argument("--data-dir", default="data/raw", help="Input dataset directory")
    parser.add_argument("--output-dir", default="outputs", help="Output directory")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cfg = read_training_params(args.config)
    set_seed(int(cfg.get("seed", 42)))

    dataset = DatasetLoader(args.data_dir).load_domain_dataset(args.domain)
    tokenized = DataPreprocessor().preprocess(dataset)
    trainer = CustomLoRATrainer(
        TrainerConfig(
            epochs=int(cfg.get("epochs", 2)),
            learning_rate=float(cfg.get("learning_rate", 2e-4)),
            output_dir=Path(args.output_dir),
        ),
        callbacks=[LoggingCallback()],
    )
    metrics = trainer.train(tokenized)
    print(f"Training completed: {metrics}")


if __name__ == "__main__":
    main()
