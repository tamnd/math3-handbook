"""The functions that the figures of Chapter 7 of T3 share: the zeros, psi(x), and sums over the zeros."""
from math import log, pi

import numpy as np

from _anpt import primes
from _anzf import zeros


def heights(T):
    """The heights of the zeros of zeta up to T <= 1000, with a check of their number at the known places."""
    g = zeros(14, T, 0.05)
    for h, n in ((50, 10), (100, 29), (200, 79), (500, 269), (1000, 649)):
        assert h > T or int((g <= h).sum()) == n
    return g


def mangoldt(n):
    """The array of Lambda(0) = 0, Lambda(1), ..., Lambda(n)."""
    v = np.zeros(n + 1)
    for p in primes(n):
        q = p
        while q <= n:
            v[q] = log(p)
            q *= p
    return v


def wave(x, g):
    """x^rho/rho + its conjugate for rho = 1/2 + ig, for an array x."""
    x = np.asarray(x, float)
    rho = 0.5 + 1j * g
    return 2 * (np.exp(rho * np.log(x)) / rho).real


def smooth(x):
    x = np.asarray(x, float)
    return x - log(2 * pi) - np.log(1 - 1 / x ** 2) / 2


def from_zeros(x, g):
    """The right side of eq:anxf-explicit with the pairs of zeros in the list g."""
    out = smooth(x)
    for h in g:
        out = out - wave(x, h)
    return out


def jumps(a, b, value):
    """The points of value(psi(x), x) for a <= x <= b as a line that is vertical at each jump of psi."""
    lam = mangoldt(int(b) + 1)
    psi = float(lam[:int(a) + 1].sum())
    pts, last = [], a
    for n in [m for m in range(int(a) + 1, int(b) + 1) if lam[m] > 0] + [b]:
        pts += [(u, value(psi, u)) for u in np.linspace(last, n, 6)]
        if n != b or lam[int(b)] > 0 and b == int(b):
            psi, last = psi + lam[int(n)], n
    if lam[int(b)] > 0 and b == int(b):
        pts.append((b, value(psi, b)))
    return pts
