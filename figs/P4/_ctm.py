"""Helpers for the figures of P4, Chapter 12 (Continuous-time martingales).

The random numbers come from numpy's default generator with the seed that the caption names.
"""

import math

import numpy as np


def walk(rng, n, h):
    """A Brownian path at the times 0, h, ..., nh."""
    return np.concatenate([[0.0], np.cumsum(math.sqrt(h) * rng.standard_normal(n))])


def bridge_max(rng, x, y, h):
    """The maximum over a step of the length h from x to y, from its exact law P(max >= a) = exp(-2(a-x)(a-y)/h)."""
    return (x + y + np.sqrt((y - x) ** 2 - 2 * h * np.log(1 - rng.random(x.shape)))) / 2


def phi(x):
    """The density of N(0, 1)."""
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def tail(x):
    """P(|Z| >= x) for Z ~ N(0, 1)."""
    return math.erfc(x / math.sqrt(2))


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
