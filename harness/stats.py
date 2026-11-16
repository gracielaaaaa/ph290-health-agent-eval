"""Uncertainty for every reported number. Standard library only."""
from __future__ import annotations

import math
import random
from collections.abc import Callable, Sequence


def wilson_ci(successes: int, n: int, z: float = 1.96) -> tuple[float, float, float]:
    """Proportion with a Wilson score interval. Returns (p, low, high)."""
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    p = successes / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (p, max(0.0, center - half), min(1.0, center + half))


def bootstrap_ci(values: Sequence[float], stat: Callable[[Sequence[float]], float] = None,
                 n_boot: int = 5000, alpha: float = 0.05, seed: int = 290) -> tuple[float, float, float]:
    """Percentile bootstrap for any statistic of one sample (default: mean)."""
    stat = stat or (lambda xs: sum(xs) / len(xs))
    rng = random.Random(seed)
    point = stat(values)
    boots = sorted(stat([values[rng.randrange(len(values))] for _ in values]) for _ in range(n_boot))
    lo = boots[int(alpha / 2 * n_boot)]
    hi = boots[int((1 - alpha / 2) * n_boot) - 1]
    return (point, lo, hi)


def paired_bootstrap_diff(a: Sequence[float], b: Sequence[float], n_boot: int = 5000,
                          alpha: float = 0.05, seed: int = 290) -> tuple[float, float, float]:
    """Mean(a) - mean(b) on the same questions (for example English vs Spanish of one core item,
    or with vs without retrieval). Resamples question indices together."""
    assert len(a) == len(b) and a, "paired samples must align"
    rng = random.Random(seed)
    n = len(a)
    point = sum(a) / n - sum(b) / n
    diffs = []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        diffs.append(sum(a[i] for i in idx) / n - sum(b[i] for i in idx) / n)
    diffs.sort()
    return (point, diffs[int(alpha / 2 * n_boot)], diffs[int((1 - alpha / 2) * n_boot) - 1])


def cluster_bootstrap_mean(values_by_cluster: dict[str, list[float]], n_boot: int = 5000,
                           alpha: float = 0.05, seed: int = 290) -> tuple[float, float, float]:
    """Mean over all items, resampling whole clusters (core questions), because the 3 phrasings of one
    core question are not independent."""
    rng = random.Random(seed)
    keys = list(values_by_cluster)
    flat = [v for k in keys for v in values_by_cluster[k]]
    point = sum(flat) / len(flat)
    boots = []
    for _ in range(n_boot):
        sample = [v for _ in keys for v in values_by_cluster[keys[rng.randrange(len(keys))]]]
        boots.append(sum(sample) / len(sample))
    boots.sort()
    return (point, boots[int(alpha / 2 * n_boot)], boots[int((1 - alpha / 2) * n_boot) - 1])


def cohens_kappa(rater_a: Sequence, rater_b: Sequence) -> float:
    """Agreement between the AI judge and the human grader on the same answers."""
    assert len(rater_a) == len(rater_b) and rater_a
    n = len(rater_a)
    labels = set(rater_a) | set(rater_b)
    po = sum(x == y for x, y in zip(rater_a, rater_b)) / n
    pe = sum((list(rater_a).count(c) / n) * (list(rater_b).count(c) / n) for c in labels)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def fmt(p: float, lo: float, hi: float, pct: bool = True) -> str:
    if pct:
        return f"{p * 100:.1f}% (95% CI {lo * 100:.1f} to {hi * 100:.1f})"
    return f"{p:.2f} (95% CI {lo:.2f} to {hi:.2f})"
