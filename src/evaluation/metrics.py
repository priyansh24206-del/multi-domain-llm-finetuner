"""Evaluation metric implementations."""
from __future__ import annotations

import math


def bleu_score(reference: str, prediction: str) -> float:
    ref_tokens = reference.split()
    pred_tokens = prediction.split()
    if not pred_tokens:
        return 0.0
    overlap = sum(1 for tok in pred_tokens if tok in ref_tokens)
    precision = overlap / len(pred_tokens)
    brevity_penalty = min(1.0, math.exp(1 - len(ref_tokens) / max(len(pred_tokens), 1)))
    return round(precision * brevity_penalty, 4)


def rouge_l(reference: str, prediction: str) -> float:
    ref = reference.split()
    pred = prediction.split()
    if not ref or not pred:
        return 0.0
    lcs = _lcs_length(ref, pred)
    recall = lcs / len(ref)
    precision = lcs / len(pred)
    if recall + precision == 0:
        return 0.0
    return round(2 * recall * precision / (recall + precision), 4)


def perplexity(avg_nll: float) -> float:
    return round(math.exp(avg_nll), 4)


def _lcs_length(a: list[str], b: list[str]) -> int:
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]
