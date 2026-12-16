"""C1, Chapter 3, helpers of the figure programs on interpolation: points, weights and the barycentric formula, as in
the Go package examples/C1/interp."""

import numpy as np


def equispaced(n, a=-1.0, b=1.0):
    return np.linspace(a, b, n + 1)


def chebyshev(n):
    return np.cos(np.arange(n + 1) * np.pi / n)


def weights(x):
    x = np.asarray(x, float)
    return np.array([1 / np.prod([x[j] - x[k] for k in range(len(x)) if k != j]) for j in range(len(x))])


def bary(x, w, f, t):
    """The second barycentric form at the points t (an array); a point t equal to a node gives the value there."""
    t = np.asarray(t, float)
    d = t[:, None] - x[None, :]
    hit = d == 0
    d[hit] = 1
    q = w / d
    p = (q * f).sum(1) / q.sum(1)
    r, c = np.nonzero(hit)
    p[r] = f[c]
    return p


def lebesgue_fn(x, w, t):
    d = np.asarray(t, float)[:, None] - x[None, :]
    d[d == 0] = 1e-300
    q = w / d
    return np.abs(q).sum(1) / np.abs(q.sum(1))


def lebesgue(x, m=4000):
    """The Lebesgue constant of the sorted points x, sampled with m points in each gap."""
    x = np.sort(np.asarray(x, float))
    w = weights(x)
    best = 1.0
    for i in range(len(x) - 1):
        t = np.linspace(x[i], x[i + 1], m + 2)[1:-1]
        best = max(best, lebesgue_fn(x, w, t).max())
    return best


def runge(x):
    return 1 / (1 + 25 * np.asarray(x, float) ** 2)
