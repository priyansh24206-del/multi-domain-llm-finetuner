from pathlib import Path

from src.training.trainer_custom import CustomLoRATrainer, TrainerConfig


def test_custom_trainer_writes_metrics(tmp_path: Path):
    trainer = CustomLoRATrainer(TrainerConfig(output_dir=tmp_path, epochs=1))
    metrics = trainer.train([{"input_ids": [1, 2, 3]}])
    assert "loss" in metrics
    assert (tmp_path / "metrics.json").exists()
