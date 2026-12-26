"""Helpers for the figures of P6, Chapter 6 (Weak solutions and the martingale problem).

The paths of fig:wsol-tanaka, fig:wsol-reflection, fig:wsol-generator and fig:wsol-tightness come from SplitMix64,
with the Box-Muller transform for the normals, the generator of the Go package examples/P6/weaksolutions, so that the
figures and the worked examples read the same numbers. The other figures use numpy's default generator with the seed
that each docstring names.
"""

import math

import numpy as np

GAMMA = 0x9E3779B97F4A7C15


def uniforms(seed, count, start=0):
    """The uniforms number start, ..., start + count - 1 of the Source of examples/P6/weaksolutions with the seed:
    the k-th state of SplitMix64 is seed + k * 0x9E3779B97F4A7C15 modulo 2^64."""
    k = np.arange(start + 1, start + count + 1, dtype=np.uint64)
    z = np.uint64(seed) + k * np.uint64(GAMMA)
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    z = z ^ (z >> np.uint64(31))
    return ((z >> np.uint64(11)).astype(np.float64) + 0.5) / float(1 << 53)


def normals(seed, count, start=0):
    """The normals number start, ..., start + count - 1 of the Source, by Box-Muller on consecutive pairs of
    uniforms; start and count are even. The normals 2m and 2m + 1 come from the uniforms 2m and 2m + 1."""
    x = uniforms(seed, count, start)
    u, v = x[0::2], x[1::2]
    r = np.sqrt(-2 * np.log(u))
    out = np.empty(count)
    out[0::2], out[1::2] = r * np.cos(2 * np.pi * v), r * np.sin(2 * np.pi * v)
    return out


def euler(b, sigma, x0, h, w):
    """The scheme of Euler and Maruyama for dX = b(X) dt + sigma(X) dB from x0 with the step h, for the increments
    w of B (one row for each path), at the points k h, as the rows of an array."""
    x = np.empty((w.shape[0], w.shape[1] + 1))
    x[:, 0] = x0
    for k in range(w.shape[1]):
        x[:, k + 1] = x[:, k] + b(x[:, k]) * h + sigma(x[:, k]) * w[:, k]
    return x


def tanaka_b(x):
    """The left sums of sgn(X) dX along a path x, with sgn(0) = -1."""
    return np.concatenate([[0.0], np.cumsum(np.where(x[:-1] > 0, 1.0, -1.0) * np.diff(x))])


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


def steps(edges, heights):
    """The outline of a histogram, as the points of a curve."""
    pts = [(float(edges[0]), 0.0)]
    for a, b, y in zip(edges[:-1], edges[1:], heights):
        pts += [(float(a), round(float(y), 4)), (float(b), round(float(y), 4))]
    return pts + [(float(edges[-1]), 0.0)]


def box(c, x, y, w, h, lines, color="ink", width=0.6, size="footnotesize"):
    """A rounded box with the centre (x, y), the width w and the height h, and lines of words in it, from the top."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2, color=color, width=width)
    gap = h / (len(lines) + 1)
    for i, words in enumerate(lines):
        c.text((x, y + h / 2 - (i + 1) * gap), words, size=size)


def sqrt_sigma(x):
    """The diffusion coefficient 1 + min(1, sqrt|x|) of ex:wsol-scheme-law."""
    return 1 + np.minimum(1.0, np.sqrt(np.abs(x)))


SQRT2PI = math.sqrt(2 * math.pi)
