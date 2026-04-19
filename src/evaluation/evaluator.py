"""Evaluation pipeline for predictions."""
from __future__ import annotations

from src.evaluation.metrics import bleu_score, rouge_l, perplexity


def evaluate_pairs(pairs: list[dict[str, str]], avg_nll: float = 2.0) -> dict[str, float]:
    if not pairs:
        raise ValueError("pairs cannot be empty")

    bleu = sum(bleu_score(p["reference"], p["prediction"]) for p in pairs) / len(pairs)
    rouge = sum(rouge_l(p["reference"], p["prediction"]) for p in pairs) / len(pairs)
    ppl = perplexity(avg_nll)
    return {"bleu": round(bleu, 4), "rouge_l": round(rouge, 4), "perplexity": ppl}
