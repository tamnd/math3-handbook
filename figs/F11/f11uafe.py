"""Shared code for the figures of F11, Chapter 4 (no figure here): sampled curves for paths and loops, arrow heads
on curves, and the permutations of a small set with their composition, first one and then the other.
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


def loop(center, start, n=72):
    """A closed loop through `start`: the circle around `center` through `start`, counterclockwise from start."""
    c, s = np.asarray(center, float), np.asarray(start, float)
    r = np.hypot(*(s - c))
    a0 = np.arctan2(s[1] - c[1], s[0] - c[0])
    a = a0 + np.linspace(0, 2 * np.pi, n)
    return np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a)], axis=1)


def petal(base, angle, length, half, n=61):
    """A loop at `base` in the shape of a petal: the polar curve r = length * cos(90 phi / half) for phi from -half
    to half degrees, turned to point in the direction `angle` (degrees). It runs counterclockwise."""
    b = np.asarray(base, float)
    phi = np.linspace(-half, half, n)
    r = length * np.cos(np.radians(90 * phi / half))
    a = np.radians(angle + phi)
    return np.stack([b[0] + r * np.cos(a), b[1] + r * np.sin(a)], axis=1)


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


def shorten(p, q, a, b=None):
    """The segment from p to q with a removed at the start and b (default a) at the end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.hypot(*(q - p))
    return p + a * d, q - (a if b is None else b) * d


def perms(n):
    """The permutations of {0, ..., n-1} as tuples of values, in lexicographic order."""
    return list(permutations(range(n)))


def then(p, q):
    """First p, then q: the permutation that sends i to q[p[i]]."""
    return tuple(q[p[i]] for i in range(len(p)))
