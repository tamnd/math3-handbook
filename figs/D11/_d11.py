"""Helpers for the figures of D11: points on a circle, the chords between them and the regions they make.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from _d11 import ...

The regions of a disc cut by chords are counted by Euler's formula, as in examples/D11/smallcases: the vertices are
the points on the circle and the distinct points where chords meet inside, each chord has one edge more than it has
inner points, the circle gives one arc for each point, and F = E - V + 2 counts the face outside as well.
"""

from __future__ import annotations

import math


def on_circle(angles_deg, r: float = 1.0, centre=(0.0, 0.0)):
    """The points of the circle (centre, r) at the given angles in degrees."""
    cx, cy = centre
    return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angles_deg]


def _side(a, b, c) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def chord_cross(p, q, r, s):
    """The point where the chords pq and rs cross inside the circle, or None."""
    d1, d2, d3, d4 = _side(p, q, r), _side(p, q, s), _side(r, s, p), _side(r, s, q)
    if d1 * d2 >= 0 or d3 * d4 >= 0:
        return None
    t = d1 / (d1 - d2)
    return (r[0] + t * (s[0] - r[0]), r[1] + t * (s[1] - r[1]))


def chords(pts):
    """All chords between the points, as pairs of points."""
    return [(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts))]


def inner_points(pts):
    """The distinct points where chords meet inside the disc, each with the number of chords through it."""
    out: list[list] = []
    cs = chords(pts)
    for a in range(len(cs)):
        for b in range(a + 1, len(cs)):
            x = chord_cross(*cs[a], *cs[b])
            if x is None:
                continue
            for y in out:
                if math.dist(x, y[0]) < 1e-9:
                    y[1].update((a, b))
                    break
            else:
                out.append([x, {a, b}])
    return [(x, len(s)) for x, s in out]


def regions(pts) -> int:
    """The number of regions of the disc, by Euler's formula."""
    n = len(pts)
    cs = chords(pts)
    on = [0] * len(cs)
    inner = []
    for a in range(len(cs)):
        for b in range(a + 1, len(cs)):
            x = chord_cross(*cs[a], *cs[b])
            if x is None:
                continue
            for k, y in enumerate(inner):
                if math.dist(x, y[0]) < 1e-9:
                    break
            else:
                inner.append((x, set()))
                k = len(inner) - 1
            inner[k][1].update((a, b))
    for x, s in inner:
        for c in s:
            on[c] += 1
    v = n + len(inner)
    e = n + sum(k + 1 for k in on)
    return e - v + 2 - 1


def binom(n: int, k: int) -> int:
    return math.comb(n, k) if 0 <= k <= n else 0


def inversions(p) -> int:
    """The number of pairs i < j with p[i] > p[j]."""
    return sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])


def sliding_board(c, x0: float, y0: float, rows, s: float = 0.32, mark=(), fill=None, size: str = "footnotesize"):
    """A board of a sliding puzzle with its lower left corner at (x0, y0): rows is a list of rows of tiles, top row
    first, with 0 for the blank. The tiles in mark get the accent tint, the blank stays white."""
    from mhb.figlib import tint
    n = len(rows)
    for r, row in enumerate(rows):
        for k, t in enumerate(row):
            x, y = x0 + k * s, y0 + (n - 1 - r) * s
            if t == 0:
                c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="light", width=0.4)
                continue
            f = tint("accent", 0.65) if t in mark else (fill or tint("accent", 0.9))
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=0.5, fill=f)
            c.label((x + s / 2, y + s / 2), str(t), pos="center", size=size)
