"""Helpers for the figures of P6, Chapter 1 (Quadratic variation and continuous semimartingales).

The random numbers come from numpy's default generator with the seed that each program names.
"""

import math

import numpy as np


def walk(rng, n, h):
    """A Brownian path at the times 0, h, ..., nh."""
    return np.concatenate([[0.0], np.cumsum(math.sqrt(h) * rng.standard_normal(n))])


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 4)) for i in sorted(keep)]


def sums(b, m):
    """The sums of the squared and of the absolute increments of the grid path b along every m-th grid point."""
    d = np.diff(b[::m])
    return float(np.sum(d * d)), float(np.sum(np.abs(d)))


def phi_cdf(x):
    """The distribution function of N(0, 1)."""
    return 0.5 * math.erfc(-x / math.sqrt(2))
