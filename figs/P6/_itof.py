"""Helpers for the figures of P6, Chapter 3 (Itô's formula).

The path of fig:itof-taylor comes from SplitMix64 with the Box-Muller transform, the generator of the Go packages
examples/P6/itointegral and examples/P6/itoformula, so that the figure and the worked example of Section 3.1 read the
same path as Section 2.1. The other figures use numpy's default generator with the seed that each docstring names.
"""

import math

import numpy as np


def normals(seed, count, start=0):
    """The normals number start, ..., start + count - 1 of the Source of examples/P6/itoformula with the seed, in
    order, computed at once: the k-th state of SplitMix64 is seed + k * 0x9E3779B97F4A7C15 modulo 2^64. start and
    count are even."""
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


def paths(rng, count, steps, t):
    """count Brownian paths from 0 at the times k t/steps, k = 0, ..., steps, as the rows of an array."""
    z = math.sqrt(t / steps) * rng.standard_normal((count, steps))
    return np.concatenate([np.zeros((count, 1)), np.cumsum(z, axis=1)], axis=1)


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
