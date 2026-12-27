"""Helpers for the figures of P6, Chapter 9 (Local time and Tanaka's formula).

The paths come from SplitMix64 with the Box-Muller transform, the generator of the Go package examples/P6/localtime,
so that the figures and the worked examples read the same numbers. The seed 2110 gives the path of ex:ltim-one-path
(2^16 steps on [0, 1]); the seed 96 gives the walks of the theorem of Ray and Knight in Section 9.8.
"""

import numpy as np

GAMMA = 0x9E3779B97F4A7C15
STEPS = 1 << 16


def uniforms(seed, count, start=0):
    """The uniforms number start, ..., start + count - 1 of the Source of examples/P6/localtime with the seed: the
    k-th state of SplitMix64 is seed + k * 0x9E3779B97F4A7C15 modulo 2^64."""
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


def path(seed, n=STEPS, t=1.0):
    """The Brownian path of Source.Path(n, t) for a fresh Source with the seed: the points k t/n, k = 0, ..., n."""
    return np.concatenate([[0.0], np.cumsum(np.sqrt(t / n) * normals(seed, n))])


def sgn(x):
    """The sign with sgn(0) = -1."""
    return np.where(x > 0, 1.0, -1.0)


def sgn_integral(x, a=0.0):
    """The left sums of sgn(X - a) dX along a path x."""
    return np.concatenate([[0.0], np.cumsum(sgn(x[:-1] - a) * np.diff(x))])


def tanaka(x, a=0.0):
    """The sums of TanakaLocalTime: |x_k - a| - |x_0 - a| - sum_{j < k} sgn(x_j - a)(x_{j+1} - x_j)."""
    return np.abs(x - a) - abs(x[0] - a) - sgn_integral(x, a)


def band(x, h, eps, a=0.0):
    """The running estimates (1/(2 eps)) h #{j < k : |x_j - a| < eps} of Occupation, at every grid point."""
    return np.concatenate([[0.0], np.cumsum(np.abs(x[:-1] - a) < eps)]) * h / (2 * eps)


def skorokhod(y):
    """The map of Skorokhod of a sequence y with y_0 >= 0: the pair (z, l)."""
    l = np.maximum.accumulate(np.maximum(0.0, -y))
    return y + l, l


def ray_knight(seed, n, walks):
    """The profiles v_j = V_j / n, j = 0, ..., n, of RayKnight for walks consecutive walks of one Source: each step
    uses one uniform, up if it is at least 1/2. The walk held at 0 is the map of Skorokhod of the free walk."""
    out = np.zeros((walks, n + 1))
    start = 0
    for i in range(walks):
        block = 4 * n * n
        while True:
            w = np.concatenate([[0], np.cumsum(np.where(uniforms(seed, block, start) >= 0.5, 1, -1))])
            j = w + np.maximum.accumulate(np.maximum(0, -w))
            hit = np.flatnonzero(j == n)
            if len(hit):
                break
            block *= 2
        tau = int(hit[0])
        out[i] = np.bincount(j[:tau], minlength=n + 1)[: n + 1] / n
        start += tau
    return out


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 4)) for i in sorted(keep)]


def curve(f, t0, t1, n=200):
    """The points (t, f(t)) on a grid of n + 1 points of [t0, t1]."""
    return [(round(float(t), 4), round(float(f(t)), 4)) for t in np.linspace(t0, t1, n + 1)]


def steps(edges, heights):
    """The outline of a histogram, as the points of a curve."""
    pts = [(float(edges[0]), 0.0)]
    for a, b, y in zip(edges[:-1], edges[1:], heights):
        pts += [(float(a), round(float(y), 4)), (float(b), round(float(y), 4))]
    return pts + [(float(edges[-1]), 0.0)]
