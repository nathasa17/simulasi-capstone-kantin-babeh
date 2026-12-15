"""Fungsi analisis output: CI t untuk rata-rata antarreplikasi."""
import numpy as np
from scipy.stats import t


def ci_mean(values, confidence=0.95):
    x = np.asarray(values, dtype=float)
    if not 0 < confidence < 1:
        raise ValueError("Confidence harus di antara 0 dan 1")
    if len(x) < 2 or not np.isfinite(x).all():
        raise ValueError("Butuh minimal dua nilai valid; tangani missing secara eksplisit")
    mean = x.mean()
    half = t.ppf((1 + confidence) / 2, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return mean, mean - half, mean + half, half
