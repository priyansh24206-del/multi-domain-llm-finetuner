"""Preprocessing and tokenization utilities."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PreprocessConfig:
    max_length: int = 512


class DataPreprocessor:
    def __init__(self, config: PreprocessConfig | None = None) -> None:
        self.config = config or PreprocessConfig()

    def preprocess(self, batch: list[dict[str, str]]) -> list[dict[str, list[int] | str]]:
        tokenized: list[dict[str, list[int] | str]] = []
        for item in batch:
            prompt = f"Instruction: {item['input']}\nResponse:"
            response = item["output"]
            tokenized.append(
                {
                    "prompt": prompt,
                    "response": response,
                    "input_ids": self._simple_tokenize(prompt + " " + response),
                }
            )
        return tokenized

    def _simple_tokenize(self, text: str) -> list[int]:
        tokens = text.strip().split()
        return [min(len(tok), 32000) for tok in tokens[: self.config.max_length]]
