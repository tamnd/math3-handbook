"""Shared code for the figures of F11, Chapter 2 (no figure here): curves for paths, the winding number of a closed
curve, a box around a label for the ends of an arrow, and the permutations of a small set with their composition.
"""

from itertools import permutations

import numpy as np


def bezier(p0, p1, p2, p3=None, n=40):
    """The samples of a quadratic Bézier curve (p3 None) or a cubic one, from p0 to the last point."""
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = (np.asarray(p, float) for p in (p0, p1, p2))
    if p3 is None:
        return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    p3 = np.asarray(p3, float)
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def trans(p, q):
    """The concatenation of two sampled paths whose ends meet: first p, then q."""
    assert np.allclose(p[-1], q[0]), "the end of p is the start of q"
    return np.vstack([p, q[1:]])


def winding(curve, q):
    """The winding number of the closed sampled curve around the point q."""
    d = np.asarray(curve, float) - np.asarray(q, float)
    a = np.arctan2(d[:, 1], d[:, 0])
    da = np.diff(np.append(a, a[0]))
    da = (da + np.pi) % (2 * np.pi) - np.pi
    return int(round(da.sum() / (2 * np.pi)))


def mid_arrow(c, pts, color="ink", width=0.7, at=0.55):
    """An arrow head on the curve pts, at the fraction `at` of its samples."""
    k = int(at * (len(pts) - 1))
    c.path([pts[k - 1], pts[k + 1]], color=color, width=width, arrow="->")


def loop(center, r, start, n=60):
    """A closed loop through `start`: a circle of radius r with its centre at `center`, as samples from start."""
    cx, cy = center
    a0 = np.arctan2(start[1] - cy, start[0] - cx)
    a = a0 + np.linspace(0, 2 * np.pi, n)
    return np.stack([cx + r * np.cos(a), cy + r * np.sin(a)], axis=1)


def box_exit(center, half, toward):
    """The point where the ray from `center` toward the point `toward` leaves the box with half sizes `half`."""
    c = np.asarray(center, float)
    d = np.asarray(toward, float) - c
    s = min(half[0] / abs(d[0]) if d[0] else np.inf, half[1] / abs(d[1]) if d[1] else np.inf)
    return c + s * d


def perms(n):
    """The permutations of {0, ..., n-1} as tuples of values."""
    return list(permutations(range(n)))


def compose(g, f):
    """The permutation g after f."""
    return tuple(g[f[i]] for i in range(len(f)))


def inverse(g):
    out = [0] * len(g)
    for i, j in enumerate(g):
        out[j] = i
    return tuple(out)


def cycles(g):
    """The cycle notation of g on the points 1, ..., n, as LaTeX: e for the identity, (1\\,2) for a swap."""
    seen, out = set(), []
    for i in range(len(g)):
        if i in seen or g[i] == i:
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(j + 1)
            j = g[j]
        out.append("(" + r"\,".join(str(k) for k in cyc) + ")")
    return "".join(out) or "e"
