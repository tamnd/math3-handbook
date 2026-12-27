"""Helpers for the figures of P6, Chapter 8 (Martingale representation).

The paths of fig:mrep-cube, fig:mrep-malliavin and fig:mrep-martingale come from SplitMix64, with the Box-Muller
transform for the normals, the generator of the Go package examples/P6/representation, so that the figures and the
worked examples read the same numbers. The seeds are the ones of representation_test.go: 2028 for the path of
ex:mrep-cube, 82 for the inner samples of the conditional means, 81 for the paths of the digital payoff.
"""

import math

import numpy as np

GAMMA = 0x9E3779B97F4A7C15
CUBE_SEED, MART_SEED, INNER_SEED = 2028, 81, 82


def uniforms(seed, count, start=0):
    """The uniforms number start, ..., start + count - 1 of the Source of examples/P6/representation with the seed:
    the k-th state of SplitMix64 is seed + k * 0x9E3779B97F4A7C15 modulo 2^64."""
    k = np.arange(start + 1, start + count + 1, dtype=np.uint64)
    z = np.uint64(seed) + k * np.uint64(GAMMA)
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    z = z ^ (z >> np.uint64(31))
    return ((z >> np.uint64(11)).astype(np.float64) + 0.5) / float(1 << 53)


def normals(seed, count, start=0):
    """The normals number start, ..., start + count - 1 of the Source, by Box-Muller on consecutive pairs of
    uniforms; start and count are even."""
    x = uniforms(seed, count, start)
    u, v = x[0::2], x[1::2]
    r = np.sqrt(-2 * np.log(u))
    out = np.empty(count)
    out[0::2], out[1::2] = r * np.cos(2 * np.pi * v), r * np.sin(2 * np.pi * v)
    return out


def path(seed, steps, start=0):
    """The Brownian path on [0, 1] with the given number of steps, from the normals start, start + 1, ... of the
    Source: the method Path of the Go package."""
    w = math.sqrt(1 / steps) * normals(seed, steps, start)
    return np.concatenate([[0.0], np.cumsum(w)])


def left_sums(h, b):
    """The running left sums of int h(s, B_s) dB_s along the path b on the grid k / n of [0, 1]."""
    n = len(b) - 1
    s = np.arange(n) / n
    return np.concatenate([[0.0], np.cumsum(h(s, b[:-1]) * np.diff(b))])


def cube(s, b):
    """The integrand 3 (B_s^2 + 1 - s) of B_1^3."""
    return 3 * (b * b + 1 - s)


def cube_martingale(s, b):
    """The martingale E[B_1^3 | F_s] = B_s^3 + 3 (1 - s) B_s."""
    return b ** 3 + 3 * (1 - s) * b


def Phi(x):
    """The standard normal distribution function."""
    return 0.5 * math.erfc(-x / math.sqrt(2))


def density(x):
    """The standard normal density."""
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def digital(t, x):
    """The integrand phi(x / sqrt(1 - t)) / sqrt(1 - t) of 1{B_1 > 0}."""
    r = math.sqrt(1 - t)
    return density(x / r) / r


def hermite(n, x):
    """The Hermite polynomial He_n(x) of probability, by He_{k+1} = x He_k - k He_{k-1}."""
    prev, cur = 1.0, x
    if n == 0:
        return prev
    for k in range(1, n):
        prev, cur = cur, x * cur - k * prev
    return cur


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 3)) for i in sorted(keep)]


def curve(f, t0, t1, n=200):
    """The points (t, f(t)) on a grid of n + 1 points of [t0, t1]."""
    return [(round(float(t), 4), round(float(f(t)), 4)) for t in np.linspace(t0, t1, n + 1)]


def box(c, x, y, w, h, lines, color="ink", width=0.6, size="footnotesize"):
    """A rounded box with the centre (x, y), the width w and the height h, and lines of words in it, from the top."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2, color=color, width=width)
    gap = h / (len(lines) + 1)
    for i, words in enumerate(lines):
        c.text((x, y + h / 2 - (i + 1) * gap), words, size=size)
