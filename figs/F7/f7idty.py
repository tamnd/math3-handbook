"""Shared code for the figures of F7, Chapter 11 (no figure here): curves for paths, a test of a point inside a
closed curve, and the permutations of a small finite set with their composition.
"""

from itertools import permutations, product

import numpy as np


def bezier(p0, p1, p2, p3=None, n=40):
    """The samples of a quadratic Bézier curve (p3 None) or a cubic one, from p0 to the last point."""
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = (np.asarray(p, float) for p in (p0, p1, p2))
    if p3 is None:
        return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    p3 = np.asarray(p3, float)
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def winding(poly, q):
    """The winding number of the closed polygon poly around the point q."""
    d = np.asarray(poly, float) - np.asarray(q, float)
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


def maps(n, m):
    """The maps from {0..n-1} to {0..m-1} as tuples of values, as Maps of examples/F7/idty."""
    return list(product(range(m), repeat=n))


def bijective(f, n, m):
    """True when f has a left and a right inverse, by a search as in BiInvertible of examples/F7/idty."""
    gs = maps(m, n)
    left = any(all(g[f[i]] == i for i in range(n)) for g in gs)
    right = any(all(f[g[j]] == j for j in range(m)) for g in gs)
    return left and right


def compose(g, f):
    """The permutation g after f."""
    return tuple(g[f[i]] for i in range(len(f)))


def perms(n):
    return list(permutations(range(n)))
