"""P4, Chapter 4: helpers for the figures of the chapter on mixing.

The lazy walks on the cycle and the hypercube, two cliques joined by an edge, the distance to stationarity by powers
of the matrix, and the exact distance after riffle shuffles.
"""

import math
from fractions import Fraction

import numpy as np


def lazy_cycle(n):
    P = np.eye(n) / 2
    for x in range(n):
        P[x, (x + 1) % n] += 0.25
        P[x, (x - 1) % n] += 0.25
    return P


def distance(P, pi, T):
    """d(0), ..., d(T): the largest total variation distance between a row of P^t and pi."""
    out, Q = [], np.eye(len(P))
    for _ in range(T + 1):
        out.append(np.abs(Q - pi).sum(axis=1).max() / 2)
        Q = Q @ P
    return out


def eulerian(n):
    """a[r] is the number of orders of n cards with r rising sequences, r = 1, ..., n."""
    a = [0, 1]
    for m in range(2, n + 1):
        b = [0] * (m + 1)
        for r in range(1, m + 1):
            b[r] = (m - r + 1) * a[r - 1] + (r * a[r] if r < m else 0)
        a = b
    return a


def riffle_tv(n, k):
    """The distance to the uniform law of n cards after k riffle shuffles, exact up to the last rounding."""
    f, s = math.factorial(n), Fraction(0)
    for r, c in enumerate(eulerian(n)):
        if r:
            s += c * abs(Fraction(math.comb(2 ** k + n - r, n), 2 ** (n * k)) - Fraction(1, f))
    return float(s / 2)


def two_modes(beta=6.0):
    """The Metropolis chain on {0, ..., 30} for the target exp(-beta ((x-15)^2 - 64)^2 / 64^2), and the target."""
    x = np.arange(31)
    pi = np.exp(-beta * (((x - 15) ** 2 - 64) / 64) ** 2)
    pi /= pi.sum()
    P = np.zeros((31, 31))
    for i in range(31):
        for j in (i - 1, i + 1):
            if 0 <= j < 31:
                P[i, j] = min(1.0, pi[j] / pi[i]) / 2
        P[i, i] = 1 - P[i].sum()
    return P, pi
