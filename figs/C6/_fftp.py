"""Helpers for the figures of C6, Chapter 3: the noise, the windows and the counts of examples/C6/fft."""

import math

import numpy as np


def uniform(seed):
    """Uniform numbers in [0, 1) from SplitMix64, the same as Rand.Float in periodogram.go."""
    m = (1 << 64) - 1
    s = seed
    while True:
        s = (s + 0x9E3779B97F4A7C15) & m
        z = s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & m
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & m
        z ^= z >> 31
        yield (z >> 11) / (1 << 53)


def noise(seed, n):
    """n normal numbers with the mean 0 and the variance 1, by the method of Box and Muller."""
    u = uniform(seed)
    return np.array([math.sqrt(-2 * math.log(1 - next(u))) * math.cos(2 * math.pi * next(u)) for _ in range(n)])


def cosine(N, *a):
    """a[0] - a[1] cos(2 pi n/N) + a[2] cos(4 pi n/N) - ..."""
    n = np.arange(N)
    return sum((-1) ** j * v * np.cos(2 * np.pi * j * n / N) for j, v in enumerate(a))


def kaiser(N, beta):
    u = 2 * np.arange(N) / N - 1
    return np.i0(beta * np.sqrt(1 - u * u)) / np.i0(beta)


def at(x, p):
    """The transform of x at the positions p in bins."""
    p = np.atleast_1d(np.asarray(p, float))
    return np.exp(-2j * np.pi * np.outer(p, np.arange(len(x))) / len(x)) @ x


def db(g):
    return 20 * np.log10(np.maximum(np.abs(g), 1e-300))


def tone(N, a, nu, F):
    return a * np.cos(2 * np.pi * nu * np.arange(N) / F)
