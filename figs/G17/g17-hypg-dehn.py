"""G17, Chapter 4, fig:hypg-dehn.

Three octagons of the tiling of fig:qiso-tiling in a row: the octagon P in the middle and its neighbours at two opposite
sides. The region has 20 edges and 20 vertices on its boundary, and each outer octagon has 7 edges on it. On the right
the common edge of P and the right octagon replaces these 7 edges, and 14 edges are left.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N = 8
RIN = math.acosh(1 / math.tan(math.pi / N))
ROUT = math.acosh(1 / math.tan(math.pi / N) ** 2)
CORNERS = [math.tanh(ROUT / 2) * cmath.exp(2j * math.pi * (k - 0.5) / N) for k in range(N + 1)]


def rotate(t):
    return np.array([[cmath.exp(0.5j * t), 0], [0, cmath.exp(-0.5j * t)]])


def push(d):
    return np.array([[math.cosh(d / 2), math.sinh(d / 2)], [math.sinh(d / 2), math.cosh(d / 2)]], dtype=complex)


def act(m, z):
    return (m[0, 0] * z + m[0, 1]) / (m[1, 0] * z + m[1, 1])


def partner(k):
    return k + 2 if k % 4 in (0, 1) else k - 2


def geodesic(z, w, n):
    u = (w - z) / (1 - z.conjugate() * w)
    s = [math.tanh(math.atanh(abs(u)) * i / n) * u / abs(u) for i in range(n + 1)]
    return [(v + z) / (1 + z.conjugate() * v) for v in s]


GENS = [rotate(2 * math.pi * k / N) @ push(2 * RIN) @ rotate(math.pi - 2 * math.pi * partner(k) / N) for k in range(N)]
ALL = [np.eye(2, dtype=complex)]


def known(m):
    a = np.array(ALL)
    return bool(np.any(np.abs(a[:, 0, 1] / a[:, 1, 1] - m[0, 1] / m[1, 1]) < 1e-7))


layer = list(ALL)
for _ in range(3):
    new = []
    for m in layer:
        for g in GENS:
            if not known(m @ g):
                new.append(m @ g)
                ALL.append(m @ g)
    layer = new
assert len(ALL) == 1 + 8 + 56 + 392


def xy(pts):
    return [(z.real, z.imag) for z in pts]


def outline(m):
    pts = []
    for k in range(N):
        z, w = act(m, CORNERS[k]), act(m, CORNERS[k + 1])
        size = abs(z - w)
        n = 16 if size > 0.3 else 8 if size > 0.1 else 3 if size > 0.03 else 1
        pts += geodesic(z, w, n)[:-1]
    return xy(pts)


def same(z, w):
    return abs(z - w) < 1e-7


def edges(m):
    c = [act(m, z) for z in CORNERS]
    return list(zip(c[:-1], c[1:]))


def border(ms):
    # the edges that lie on one octagon only; two neighbours run through a common edge in opposite directions
    e = [x for m in ms for x in edges(m)]
    e = [x for x in e if not any(same(x[0], y[1]) and same(x[1], y[0]) for y in e)]
    way = [e.pop(0)]
    while e:
        k = next(i for i, x in enumerate(e) if same(x[0], way[-1][1]))
        way.append(e.pop(k))
    assert same(way[-1][1], way[0][0])
    return way


MIDDLE, RIGHT, LEFT = ALL[0], GENS[0], GENS[4]
BEFORE, AFTER = border([MIDDLE, RIGHT, LEFT]), border([MIDDLE, LEFT])
assert len(BEFORE) == 20 and len(AFTER) == 14


def shared(m):
    # the edges of m on the first path, and the edge that is not on it
    on = [x for x in edges(m) if any(same(x[0], y[0]) and same(x[1], y[1]) for y in BEFORE)]
    off = [x for x in edges(m) if not any(same(x[0], y[0]) and same(x[1], y[1]) for y in BEFORE)]
    return on, off


assert all(len(shared(m)[0]) == 7 and len(shared(m)[1]) == 1 for m in (RIGHT, LEFT))
assert len(shared(MIDDLE)[0]) == 6
ALT = ("Two discs with the pale lines of a tiling by octagons. In the left one a thick closed path goes around three "
       "octagons in a row. The edges between the middle octagon and the two outer ones are coloured. In the right one "
       "the path goes around the middle octagon and the left one only, and one of the two coloured edges is now a part "
       "of the path.")


@figure("g17-hypg-dehn", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def dehn(a, b):
    for panel, way, inside in ((a, BEFORE, (MIDDLE, RIGHT, LEFT)), (b, AFTER, (MIDDLE, LEFT))):
        panel.view(-1.02, 1.02, -1.02, 1.02)
        for m in inside:
            panel.path(outline(m), color=None, closed=True, fill=tint("accent", 0.82))
        for m in ALL:
            panel.path(outline(m), color="muted", width=0.3, closed=True)
        panel.circle((0, 0), 1.0, color="muted", width=0.6)
        panel.path(xy([p for z, w in way for p in geodesic(z, w, 12)[:-1]]), color="ink", width=1.6, closed=True)
        for m in (RIGHT, LEFT):
            z, w = shared(m)[1][0]
            panel.path(xy(geodesic(z, w, 12)), color="accent", width=2.0)
        for z, w in way:
            panel.point((z.real, z.imag), r=1.3)
    a.caption = "a closed path with $20$ edges"
    b.caption = "after one step, $14$ edges"
