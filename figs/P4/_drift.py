"""P4, Chapter 3: helpers for the figures of the chapter on harmonic functions and drift conditions.

Paths of the queue X' = max(X - 1, 0) + A with Poisson arrivals, and a path thinned to the width of a figure.
"""

import numpy as np


def queue(rng, rho, n, x0=0):
    """A path X_0, ..., X_n of the queue with Poisson arrivals of mean rho."""
    a = rng.poisson(rho, n)
    x = np.empty(n + 1, dtype=int)
    x[0] = x0
    for k in range(n):
        x[k + 1] = max(x[k] - 1, 0) + a[k]
    return x


def envelope(x, bins):
    """The path x as points (k, x[k]): the first, the least, the greatest and the last value of each of bins blocks,
    in the order of the path."""
    n = len(x)
    out = []
    for i in range(bins):
        s, e = i * n // bins, (i + 1) * n // bins
        block = x[s:e]
        for k in sorted({0, int(np.argmin(block)), int(np.argmax(block)), e - s - 1}):
            out.append((float(s + k), float(block[k])))
    return out
