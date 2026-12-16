"""Shared data and laws for the figures of P2, Chapter 11 (no figure here).

LAN holds the harvests of Lan's four fertilizers (made-up data of the chapter, the same values as examples/P2/anova).
SLEEP holds Student's sleep data (Cushny and Peebles), the same values as Chapter 1. oneway() returns the sums of
squares. fsf() and fupper() are the upper tail and the upper point of the F law, by the incomplete beta function.
"""

import math

import numpy as np

LAN = {"A": [20, 22, 19, 23, 21], "B": [24, 26, 23, 25, 27], "C": [22, 20, 24, 21, 23], "D": [27, 24, 29, 26, 24]}
SLEEP1 = [0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0]
SLEEP2 = [1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4]


def oneway(groups):
    """SSB, SSW and F of a list of groups."""
    gs = [np.asarray(g, float) for g in groups]
    y = np.concatenate(gs)
    ssb = sum(len(g) * (g.mean() - y.mean()) ** 2 for g in gs)
    ssw = sum(((g - g.mean()) ** 2).sum() for g in gs)
    k, n = len(gs), len(y)
    return ssb, ssw, (ssb / (k - 1)) / (ssw / (n - k))


def betainc(a, b, x):
    """The regularized incomplete beta function I_x(a, b), by Lentz's continued fraction."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    if x > (a + 1) / (a + b + 2):
        return 1 - betainc(b, a, 1 - x)
    lf = a * math.log(x) + b * math.log(1 - x) - (math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b))
    tiny = 1e-300
    c, d = 1.0, 1 - (a + b) * x / (a + 1)
    d = 1 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 500):
        for aa in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)),
                   -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 + aa * d
            d = 1 / (d if abs(d) > tiny else tiny)
            c = 1 + aa / c
            c = c if abs(c) > tiny else tiny
            h *= d * c
        if abs(d * c - 1) < 1e-15:
            break
    return math.exp(lf) * h / a


def fsf(x, m, n):
    return betainc(n / 2, m / 2, n / (n + m * x))


def fpdf(x, m, n):
    if x <= 0:
        return 0.0
    lc = math.lgamma((m + n) / 2) - math.lgamma(m / 2) - math.lgamma(n / 2) + (m / 2) * math.log(m / n)
    return math.exp(lc + (m / 2 - 1) * math.log(x) - ((m + n) / 2) * math.log(1 + m * x / n))


def fupper(alpha, m, n):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fsf(mid, m, n) > alpha else (lo, mid)
    return (lo + hi) / 2


def midranks(y):
    y = np.asarray(y, float)
    return np.array([(y < v).sum() + ((y == v).sum() + 1) / 2 for v in y])
