"""Helpers for the figures of P6, Chapter 2 (The Itô integral).

The path of fig:itoi-three-sums comes from SplitMix64 with the Box-Muller transform, the generator of the Go package
examples/P6/itointegral, so that the figure and the worked example of Section 2.1 read the same path. The other
figures use numpy's default generator with the seed that the docstring names.
"""

import math

import numpy as np

MASK = (1 << 64) - 1


class SplitMix:
    """SplitMix64, as Source in examples/P6/itointegral."""

    def __init__(self, seed):
        self.state = seed & MASK

    def next(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return z ^ (z >> 31)

    def uniform(self):
        return ((self.next() >> 11) + 0.5) / (1 << 53)

    def normals(self):
        u, v = self.uniform(), self.uniform()
        r = math.sqrt(-2 * math.log(u))
        return r * math.cos(2 * math.pi * v), r * math.sin(2 * math.pi * v)

    def path(self, steps, t):
        """B at the points k t/steps, k = 0, ..., steps, for an even number of steps."""
        b = [0.0] * (steps + 1)
        sd = math.sqrt(t / steps)
        for k in range(1, steps + 1, 2):
            z, w = self.normals()
            b[k] = b[k - 1] + sd * z
            if k + 1 <= steps:
                b[k + 1] = b[k] + sd * w
        return np.array(b)


def normals(seed, count, start=0):
    """The normals number start, ..., start + count - 1 of SplitMix(seed).normals(), in order, computed at once: the
    k-th state of SplitMix64 is seed + k * 0x9E3779B97F4A7C15 modulo 2^64. start and count are even."""
    k = np.arange(start + 1, start + count + 1, dtype=np.uint64)
    z = np.uint64(seed) + k * np.uint64(0x9E3779B97F4A7C15)
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    z = z ^ (z >> np.uint64(31))
    x = ((z >> np.uint64(11)).astype(np.float64) + 0.5) / float(1 << 53)
    u, v = x[0::2], x[1::2]
    r = np.sqrt(-2 * np.log(u))
    out = np.empty(count)
    out[0::2], out[1::2] = r * np.cos(2 * np.pi * v), r * np.sin(2 * np.pi * v)
    return out


def sums(b, n):
    """The left, middle and right sums for int B dB with n equal intervals on the grid of the path b."""
    m = (len(b) - 1) // n
    lo, hi, mid = b[0:-1:m], b[m::m], b[m // 2 :: m]
    d = hi - lo
    return float(lo @ d), float(mid @ d), float(hi @ d)


def walk(rng, n, h):
    """A Brownian path at the times 0, h, ..., nh."""
    return np.concatenate([[0.0], np.cumsum(math.sqrt(h) * rng.standard_normal(n))])


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 3)) for i in sorted(keep)]


def bars(c, x0, width, heights, color, k):
    """A histogram: one filled box for each height."""
    for i, y in enumerate(heights):
        if y > 0:
            a = x0 + i * width
            c.region([(a, 0), (a + width, 0), (a + width, y), (a, y)], color=color, k=k, edge=color, width=0.3)
