"""The sums that the figures of Chapter 9 of T3 share, in double precision with numpy."""
from math import pi, sqrt

import numpy as np

GOLDEN = (sqrt(5) - 1) / 2


def e(x):
    """e(x) = exp(2 pi i x) for an array x."""
    x = np.asarray(x, float)
    return np.exp(2j * pi * (x - np.round(x)))


def walk(phases):
    """The partial sums 0, e(x1), e(x1) + e(x2), ... as pairs of coordinates."""
    s = np.concatenate([[0], np.cumsum(e(phases))])
    return [(float(z.real), float(z.imag)) for z in s]


def sawtooth_bounds(K, D):
    """The polynomials of lem:anex-sawtooth below and above b(x) = {x} - 1/2, as two functions."""
    k = np.arange(1, D + 1)
    room = 1 / (2 * K) + K / (pi ** 2 * D)
    w = K / (4 * pi ** 2 * k ** 2)

    def value(c0, c):
        return lambda x: c0 + 2 * (np.exp(2j * pi * np.outer(np.atleast_1d(x), k)) @ c).real

    return value(-room, w * (e(k / K) - 1)), value(room, w * (1 - e(-k / K)))


def kloosterman(p):
    """The array of S(1, b; p) for b = 1, ..., p - 1, for a prime p."""
    x = np.arange(1, p)
    inverse = np.array([pow(int(n), -1, p) for n in x])
    return np.array([np.cos(2 * pi * ((x + b * inverse) % p) / p).sum() for b in range(1, p)])
