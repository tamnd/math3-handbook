"""The functions that the figures of Chapter 3 of T3 share."""
import cmath
from math import log

import numpy as np

GAMMA = 0.5772156649015329


def primes(n):
    """The primes up to n."""
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:: i] = False
    return [int(p) for p in np.flatnonzero(s)]


def moebius(n):
    """The list of mu(0) = 0, mu(1), ..., mu(n)."""
    m = np.ones(n + 1, dtype=int)
    m[0] = 0
    for p in primes(n):
        m[p:: p] *= -1
        if p * p <= n:
            m[p * p:: p * p] = 0
    return m


def li(x):
    """The integral of 1/log t from 2 to x."""
    u, a = log(x), log(2)
    s, pu, pa = log(u / a), 1.0, 1.0
    for k in range(1, int(3 * u) + 50):
        pu, pa = pu * u / k, pa * a / k
        s += (pu - pa) / k
    return s


def zeta(s, n=60):
    """zeta(s) for Re s > 0, s != 1, by the sum of Euler and Maclaurin."""
    t = sum(cmath.exp(-s * log(k)) for k in range(1, n))
    e = cmath.exp(-s * log(n))
    b = [1 / 12, -1 / 720, 1 / 30240, -1 / 1209600]
    t += e * (n / (s - 1) + 0.5)
    f = s * e / n
    for j, c in enumerate(b):
        t += c * f
        f *= (s + 2 * j + 1) * (s + 2 * j + 2) / n ** 2
    return t
