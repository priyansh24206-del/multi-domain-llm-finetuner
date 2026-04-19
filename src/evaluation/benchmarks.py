"""Basic runtime benchmark helpers."""
from __future__ import annotations

import time
from typing import Callable


def benchmark_latency(fn: Callable[[], str], runs: int = 5) -> dict[str, float]:
    durations: list[float] = []
    for _ in range(runs):
        start = time.perf_counter()
        fn()
        durations.append(time.perf_counter() - start)
    durations.sort()
    return {
        "min_ms": round(durations[0] * 1000, 2),
        "p50_ms": round(durations[len(durations) // 2] * 1000, 2),
        "max_ms": round(durations[-1] * 1000, 2),
    }
