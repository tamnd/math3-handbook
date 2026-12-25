"""P4, Chapter 7: helpers for the figures of the chapter on renewal theory.

A simulated lamp with gamma lifetimes of shape 2 and rate 1, renewal counts, staircases and histograms.
"""

import numpy as np

SEED = 39       # the seed of the lamp in the figures opening and age


def lamp(seed, end):
    """The renewal times S_0 = 0, S_1, ... of a lamp, up to and including the first one after `end`."""
    rng = np.random.default_rng(seed)
    s = [0.0]
    while s[-1] <= end:
        s.append(s[-1] + rng.gamma(2.0))
    return s


def lamps(rng, runs, end):
    """The renewal times of many lamps as the rows of an array, long enough to pass `end` in each row."""
    n = int(end / 2 + 8 * np.sqrt(end / 4 + 1) + 10)
    s = np.cumsum(rng.gamma(2.0, size=(runs, n)), axis=1)
    assert (s[:, -1] > end).all()
    return s


def renewal_function(density, h, n):
    """U(0), U(h), ..., U(nh) by the trapezoidal rule, with z the distribution function of the density."""
    d = density(h * np.arange(n + 1))
    z = np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) * h / 2)])
    u = np.zeros(n + 1)
    u[0] = z[0]
    for m in range(1, n + 1):
        u[m] = (z[m] + h * (u[0] * d[m] / 2 + u[1:m] @ d[m - 1:0:-1])) / (1 - h * d[0] / 2)
    return u


def bars(c, x0, width, heights, color, k):
    """A histogram: one filled box for each height."""
    for i, y in enumerate(heights):
        if y > 0:
            a = x0 + i * width
            c.region([(a, 0), (a + width, 0), (a + width, y), (a, y)], color=color, k=k, edge=color, width=0.3)
