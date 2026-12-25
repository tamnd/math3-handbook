"""Helpers for the figures of P4, Chapter 13 (Donsker's invariance principle).

The random numbers come from numpy's default generator with the seed that the caption names.
"""

import math

import numpy as np


def coin(rng, shape):
    """Steps +1 and -1 with the probability 1/2 each."""
    return 2.0 * rng.integers(0, 2, shape) - 1


def expo(rng, shape):
    """Steps E - 1 with E exponential of the mean 1."""
    return rng.standard_exponential(shape) - 1


def rescaled(steps):
    """The values of the rescaled walk at the times k/n, for each row of steps with the variance 1."""
    s = np.cumsum(steps, axis=-1) / math.sqrt(steps.shape[-1])
    return np.concatenate([np.zeros(s.shape[:-1] + (1,)), s], axis=-1)


def phi(x):
    """The density of N(0, 1)."""
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 3)) for i in sorted(keep)]


def bars(c, x0, width, heights, color, k):
    """A histogram: one filled box for each height."""
    for i, y in enumerate(heights):
        if y > 0:
            a = x0 + i * width
            c.region([(a, 0), (a + width, 0), (a + width, y), (a, y)], color=color, k=k, edge=color, width=0.3)


def exit_path(rng, u, v, h):
    """A Brownian path from 0 in steps of the length h, up to its exit from (u, v). The last value is the level."""
    x = [0.0]
    while u < x[-1] < v:
        x.append(x[-1] + math.sqrt(h) * rng.standard_normal())
    x[-1] = u if x[-1] <= u else v
    return np.array(x)
