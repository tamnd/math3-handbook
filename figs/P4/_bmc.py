"""Helpers for the figures of P4, Chapter 10 (The construction of Brownian motion).

Each path is a numpy array of values at the times k/2^n on [0, 1]. The random numbers come from numpy's default
generator with the seed that the caption names.
"""

import numpy as np


def walk(seed, n):
    """A path at k/2^n from independent steps N(0, 2^-n)."""
    size = 2 ** n
    steps = np.random.default_rng(seed).standard_normal(size) / np.sqrt(size)
    return np.concatenate([[0.0], np.cumsum(steps)])


def levy(rng, n):
    """The nested midpoint paths of the levels 0, ..., n, each at its own grid."""
    b = np.array([0.0, rng.standard_normal()])
    out = [b]
    for j in range(1, n + 1):
        mid = (b[:-1] + b[1:]) / 2 + 2.0 ** (-(j + 1) / 2) * rng.standard_normal(len(b) - 1)
        new = np.empty(2 * len(b) - 1)
        new[0::2], new[1::2] = b, mid
        b = new
        out.append(b)
    return out


def wiener(xi, t):
    """The partial sum xi_0 t + sqrt(2) sum xi_k sin(k pi t)/(k pi) with k < len(xi)."""
    k = np.arange(1, len(xi))
    out = xi[0] * t
    for block in np.array_split(k, max(1, len(k) // 64)):
        out = out + np.sqrt(2) * (np.sin(np.pi * np.outer(t, block)) / (np.pi * block)) @ xi[block]
    return out


def max_steps(b):
    """The largest step between neighbours of the dyadic grid of mesh 2^-j, for j = 0, ..., n."""
    n = int(np.log2(len(b) - 1))
    return np.array([np.max(np.abs(np.diff(b[::2 ** (n - j)]))) for j in range(n + 1)])


def squares(b):
    """The sums of the squared steps on the dyadic grids of mesh 2^-j, for j = 0, ..., n."""
    n = int(np.log2(len(b) - 1))
    return np.array([np.sum(np.diff(b[::2 ** (n - j)]) ** 2) for j in range(n + 1)])


def thin(t, y, cols=420):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    if len(t) <= 2 * cols:
        return [(float(a), round(float(b), 4)) for a, b in zip(t, y)]
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), cols):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 5), round(float(y[i]), 4)) for i in sorted(keep)]
