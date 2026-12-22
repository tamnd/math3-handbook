"""Helpers of the figures of P4, Chapter 9: simulated Gaussian vectors, the conditional law, and the CO2 record."""

import math
from pathlib import Path

import numpy as np


def matrix(k, s, t=None):
    """The matrix of the numbers k(s_i, t_j)."""
    t = s if t is None else t
    return np.array([[k(a, b) for b in t] for a in s])


def factor(K, jitter=0.0):
    """A lower triangular L with L L^T = K + jitter I."""
    return np.linalg.cholesky(K + jitter * np.eye(len(K)))


def posterior(k, times, y, noise, s):
    """The mean and the covariance matrix at the times s, given the values y with the noise variance noise."""
    A = matrix(k, times) + noise * np.eye(len(times))
    ks = matrix(k, s, times)
    return ks @ np.linalg.solve(A, y), matrix(k, s) - ks @ np.linalg.solve(A, ks.T)


def band(x, lo, hi):
    """The corners of the region between the curves lo and hi over x."""
    x, lo, hi = (np.asarray(v, dtype=float).tolist() for v in (x, lo, hi))
    return list(zip(x, lo)) + list(zip(x, hi))[::-1]


def pts(x, y):
    """The points of a curve, as plain numbers."""
    return list(zip(np.asarray(x, dtype=float).tolist(), np.asarray(y, dtype=float).tolist()))


def record():
    """The monthly means at Mauna Loa: the year, the time in years (a month at its middle) and the value in ppm."""
    rows = [r.split() for r in (Path(__file__).resolve().parents[2] / "examples/P4/data/co2_mm_mlo.txt").read_text()
            .splitlines() if r.strip() and not r.startswith("#")]
    year = np.array([int(r[0]) for r in rows])
    return year, year + (np.array([int(r[1]) for r in rows]) - 0.5) / 12, np.array([float(r[3]) for r in rows])


def mauna_loa(p, d):
    """The covariance function of the text at the differences d in years, with the eleven parameters p."""
    d = np.asarray(d, dtype=float)
    return (p[0] ** 2 * np.exp(-d ** 2 / (2 * p[1] ** 2))
            + p[2] ** 2 * np.exp(-d ** 2 / (2 * p[3] ** 2) - 2 * np.sin(math.pi * d) ** 2 / p[4] ** 2)
            + p[5] ** 2 * (1 + d ** 2 / (2 * p[7] * p[6] ** 2)) ** -p[7]
            + p[8] ** 2 * np.exp(-d ** 2 / (2 * p[9] ** 2)))
