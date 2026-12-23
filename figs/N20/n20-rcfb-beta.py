"""N20, Chapter 4, fig:rcfb-beta. Three dyadic squares on a curve, their triples and the thinnest strips.

The curve is y = 1.55 + 1.05 sin(0.85 x + 0.35). The program finds the thinnest strip around the points of the curve in 3Q from the
edges of the convex hull, and it checks that the beta numbers of the sides 1, 1/2 and 1/4 fall.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(0, 9.6, 38401)
Y = 1.55 + 1.05 * np.sin(0.85 * X + 0.35)
P = np.stack([X, Y], axis=1)
SQUARES = [((1.0, 2.0), 1.0), ((4.5, 0.5), 0.5), ((8.5, 2.5), 0.25)]


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def hull(p):
    p = sorted(map(tuple, p))
    out = []
    for q in (p, p[::-1]):
        h = []
        for c in q:
            while len(h) > 1 and cross(h[-2], h[-1], c) <= 0:
                h.pop()
            h.append(c)
        out += h[:-1]
    return out


def strip(p):
    """(width, normal, lowest value, highest value) of the thinnest strip around the points p."""
    h = np.array(hull(p))
    best = None
    for a, b in zip(h, np.roll(h, -1, axis=0)):
        d = (b - a) / np.linalg.norm(b - a)
        v = h @ np.array([-d[1], d[0]])
        if best is None or v.max() - v.min() < best[0]:
            best = (v.max() - v.min(), np.array([-d[1], d[0]]), v.min(), v.max())
    return best


def cut(poly, n, c):
    """The part of the convex polygon with p.n <= c."""
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        u, v = a @ n - c, b @ n - c
        if u <= 0:
            out.append(a)
        if u * v < 0:
            out.append(a + u / (u - v) * (b - a))
    return out


def box(q, s):
    x, y = q
    return [np.array(p) for p in ((x, y), (x + s, y), (x + s, y + s), (x, y + s))]


DATA, BETA = [], []
for (x, y), s in SQUARES:
    assert (x / s).is_integer() and (y / s).is_integer()
    assert np.any((P[:, 0] >= x) & (P[:, 0] < x + s) & (P[:, 1] >= y) & (P[:, 1] < y + s))
    near = (P[:, 0] >= x - s) & (P[:, 0] < x + 2 * s) & (P[:, 1] >= y - s) & (P[:, 1] < y + 2 * s)
    w, n, lo, hi = strip(P[near])
    BETA.append(w / (2 * s))
    big = box((x - s, y - s), 3 * s)
    DATA.append(((x, y), s, big, cut(cut(big, n, hi), -n, -lo)))
assert BETA[0] > 1.5 * BETA[1] > 2.2 * BETA[2] > 0.2
ALT = ("A wave with three squares of different sizes on it, each in the middle of a square three times as large. In each large "
       "square a shaded strip holds the wave. In the largest square the strip is wide. In the smallest square it is thin "
       "compared with the square.")


@figure("n20-rcfb-beta", size=(FULL * 0.9, 2.1), alt=ALT)
def draw(c):
    for q, s, big, part in DATA:
        c.region(part, color="accent", k=0.68)
        c.path(big, color="muted", width=0.7, closed=True)
        c.path(box(q, s), color="ink", width=0.9, closed=True)
    c.path(P[::200], color="accent", width=0.8)
    (x, y), s = SQUARES[0]
    c.label((x, y), "Q", pos="above right", gap=3)
    c.label((x - s, y + 2 * s), "3Q", pos="below right", gap=3)
