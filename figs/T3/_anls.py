"""The functions that the figures of Chapter 10 of T3 share."""
from fractions import Fraction
from math import gcd

import numpy as np

from _anpt import primes


def farey(Q):
    """The fractions a/q with 1 <= a <= q <= Q and gcd(a, q) = 1, in order."""
    return sorted(Fraction(a, q) for q in range(1, Q + 1) for a in range(1, q + 1) if gcd(a, q) == 1)


def mangoldt(N):
    """The array of Lambda(1), ..., Lambda(N)."""
    v = np.zeros(N)
    for p in primes(N):
        k = p
        while k <= N:
            v[k - 1] = np.log(p)
            k *= p
    return v


def trig(a, x):
    """S(x), the sum of a[n - 1] e(n x) over n = 1, ..., len(a), for each x of a list."""
    n = np.arange(1, len(a) + 1)
    return np.exp(2j * np.pi * np.outer(np.asarray(x, dtype=float), n)) @ a


def best_constant(points, N):
    """The largest eigenvalue of the matrix sin(pi N t)/sin(pi t), t = x_r - x_s, with N on the diagonal."""
    x = np.asarray([float(p) for p in points])
    t = x[:, None] - x[None, :]
    np.fill_diagonal(t, 0.5)
    K = np.sin(np.pi * N * t) / np.sin(np.pi * t)
    np.fill_diagonal(K, N)
    return float(np.linalg.eigvalsh(K)[-1])
