"""Shared computing for the figures of N10, Chapter 11 (no figure here): Birkhoff averages along orbits, the star
discrepancy of a finite sequence by sorting, the gaps that points cut on the circle, and a histogram scaled as a
density.

These follow alg:erg-average and alg:erg-discrepancy of the Go package examples/N10/ergodic, in floating point;
math.fsum plays the part of the compensated sum.
"""

import math

import numpy as np

GOLDEN = (math.sqrt(5) - 1) / 2


def averages(values, ns):
    """The averages (1/n) (v_0 + ... + v_{n-1}) of a list of values, for each n in ns, with exact partial sums."""
    return [math.fsum(values[:n]) / n for n in ns]


def logistic_orbit(x, n):
    out = []
    for _ in range(n):
        out.append(x)
        x = 4 * x * (1 - x)
    return out


def discrepancy(xs):
    """The star discrepancy sup_t |#{i : x_i < t}/N - t| of points of [0, 1), by sorting."""
    s = np.sort(np.asarray(xs, dtype=float))
    n = len(s)
    i = np.arange(1, n + 1)
    return float(max(np.max(i / n - s), np.max(s - (i - 1) / n)))


def gaps(xs):
    """The lengths of the arcs into which points of [0, 1) cut the circle."""
    s = sorted(xs)
    return [b - a for a, b in zip(s, s[1:])] + [s[0] + 1 - s[-1]]


def distinct(vals, tol=1e-9):
    out = []
    for v in sorted(vals):
        if not out or v - out[-1] > tol:
            out.append(v)
    return out


def density_histogram(xs, bins):
    """Bars (left, right, height) of a histogram of points of [0, 1], scaled so that the bars have area 1."""
    counts, edges = np.histogram(np.asarray(xs), bins=bins, range=(0.0, 1.0))
    w = 1.0 / bins
    return [(float(edges[k]), float(edges[k + 1]), float(counts[k]) / (len(xs) * w)) for k in range(bins)]
