"""G5, Chapter 9, fig:coh-coboundary. The coboundary twice on one triangle.

The triangle [0, 1, 2] has its corners at (0, 0), (2, 0) and (1, 1.6). The 0-cochain g has the values 1, 4, 2 on the
vertices. The 1-cochain dg has the value g(v) - g(u) on the edge [u, v], which gives 3, -2, 1 on [0,1], [1,2], [0,2].
The value of ddg on the triangle is dg([1,2]) - dg([0,2]) + dg([0,1]) = -2 - 1 + 3 = 0. The program computes both
coboundaries and checks the sum, and checks that ddg = 0 for every g with values from -3 to 3.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

P = {0: np.array([0.0, 0.0]), 1: np.array([2.0, 0.0]), 2: np.array([1.0, 1.6])}
EDGES = [(0, 1), (1, 2), (0, 2)]
G = {0: 1, 1: 4, 2: 2}


def d0(g):
    return {(u, v): g[v] - g[u] for u, v in EDGES}


def d1(f):
    return f[(1, 2)] - f[(0, 2)] + f[(0, 1)]


DG = d0(G)
assert DG == {(0, 1): 3, (1, 2): -2, (0, 2): 1}
assert d1(DG) == 0
assert all(d1(d0(dict(enumerate(g)))) == 0 for g in itertools.product(range(-3, 4), repeat=3))

ALT = ("Three copies of a triangle with the corners 0, 1, 2. In the first, the corners carry the values 1, 4, 2 of "
       "g. In the second, the edges carry arrows and the values 3, -2 and 1 of the coboundary of g. In the third, "
       "the shaded triangle holds the sum -2 - 1 + 3 = 0, with a circular arrow around it.")


def triangle(c, shade=False):
    if shade:
        c.region([P[0], P[1], P[2]], color="accent", k=0.75)
    for u, v in EDGES:
        c.segment(P[u], P[v], color="muted" if not shade else "ink", width=0.7)
    c.view(-0.45, 2.45, -0.5, 1.95)


def edges(c, f, color="accent"):
    ctr = sum(P.values()) / 3
    for (u, v), x in f.items():
        p, q = P[u], P[v]
        c.segment(p, q, color=color, width=1.2)
        c.arrow(p + 0.42 * (q - p), p + 0.58 * (q - p), color=color, width=1.0)
        m = (p + q) / 2
        n = m - ctr
        c.label(m + 0.24 * n / np.linalg.norm(n), str(x), pos="center", size="footnotesize")


@figure("g5-coh-coboundary", size=(FULL, 1.6), panels=3, alt=ALT)
def plot(a, b, c):
    triangle(a)
    for k, p in P.items():
        a.point(p, f"g({k}) = {G[k]}", pos="below" if k < 2 else "above", r=2.0, color="accent", lcolor="ink",
                size="footnotesize")
    triangle(b)
    edges(b, DG)
    for k, p in P.items():
        b.point(p, r=1.5)
    b.label((1.0, 0.55), "\\delta g", pos="center", size="footnotesize")
    triangle(c, shade=True)
    c.arc((1.0, 0.53), 0.3, 110, 430, color="ink", width=0.6, arrow="->")
    c.label((1.0, 0.53), "0", pos="center", size="footnotesize")
    c.label((1.0, -0.25), "\\delta \\delta g = -2 - 1 + 3 = 0", pos="center", size="footnotesize")
