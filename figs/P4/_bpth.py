"""Helpers for the figures of P4, Chapter 11 (Path properties of Brownian motion).

A path is a numpy array of its values at the times k/2^n on [0, 1]. The random numbers come from numpy's default
generator with the seed that the caption names.
"""

import numpy as np


def walk(seed, n):
    """A path at k/2^n from independent steps N(0, 2^-n)."""
    size = 2 ** n
    steps = np.random.default_rng(seed).standard_normal(size) / np.sqrt(size)
    return np.concatenate([[0.0], np.cumsum(steps)])


def at_times(seed, t):
    """A path at the increasing times t >= 0."""
    t = np.asarray(t, dtype=float)
    return np.cumsum(np.random.default_rng(seed).standard_normal(len(t)) * np.sqrt(np.diff(t, prepend=0.0)))


def levy(h):
    """Levy's modulus sqrt(2 h log(1/h))."""
    return np.sqrt(2 * h * np.log(1 / h))


def largest(b, j):
    """The largest |B(t + h) - B(t)| for h = 2^-j over all grid times t."""
    w = (len(b) - 1) >> j
    return float(np.max(np.abs(b[w:] - b[:-w])))


def variation(b, j):
    """The sum of |B(t + h) - B(t)| over the multiples t of h = 2^-j."""
    return float(np.sum(np.abs(np.diff(b[::(len(b) - 1) >> j]))))


def changes(b, j):
    """The k >= 1 such that the path has different signs at k h and (k + 1) h, for h = 2^-j."""
    s = b[::(len(b) - 1) >> j] > 0
    return np.flatnonzero(s[1:-1] != s[2:]) + 1


def thin(t, y, cols=420):
    """The points (t, y) of a long path, t increasing, with the least and the largest y kept in each of cols columns."""
    t, y = np.asarray(t, dtype=float), np.asarray(y, dtype=float)
    keep = {0, len(t) - 1}
    if len(t) <= 2 * cols:
        keep = set(range(len(t)))
    else:
        cut = np.searchsorted(t, np.linspace(t[0], t[-1], cols + 1)[1:-1])
        for part in np.split(np.arange(len(t)), cut):
            if len(part):
                keep |= {int(part[np.argmin(y[part])]), int(part[np.argmax(y[part])])}
    return [(round(float(t[i]), 5), round(float(y[i]), 5)) for i in sorted(keep)]
