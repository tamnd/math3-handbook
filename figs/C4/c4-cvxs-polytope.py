"""C4, Chapter 1, fig:cvxs-polytope. A polytope in space as the convex hull of its vertices and as an intersection of
half-spaces.

The polytope is the unit cube 0 <= x, y, z <= 1 cut by x + y + z <= 5/2, seven inequalities in all. The program finds
the vertices as the Go function Vertices does: it solves each of the C(7, 3) = 35 sets of three active rows in exact
arithmetic and keeps the feasible solutions. It checks that there are 10 vertices (the 7 corners of the cube other
than (1, 1, 1), and (1, 1, 1/2), (1, 1/2, 1), (1/2, 1, 1)), that each has exactly 3 active rows, that the 15 edges
are the pairs of vertices with 2 common active rows, that the 7 facets have 5, 5, 5, 4, 4, 4 and 3 vertices, and
that V - E + F = 10 - 15 + 7 = 2."""

import math
from fractions import Fraction as Fr
from itertools import combinations

from _c4 import active, vertices
from mhb.figlib import FULL, figure

A = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [2, 2, 2]]
B = [1, 0, 1, 0, 1, 0, 5]
V, TRIED = vertices(A, B)
assert TRIED == 35 and len(V) == 10
H = Fr(1, 2)
assert {(1, 1, H), (1, H, 1), (H, 1, 1)} <= set(V) and (1, 1, 1) not in V
ACT = {v: active(A, B, v) for v in V}
assert all(len(s) == 3 for s in ACT.values())
EDGES = [(u, v) for u, v in combinations(V, 2) if len(ACT[u] & ACT[v]) == 2]
FACETS = [[v for v in V if i in ACT[v]] for i in range(7)]
assert len(EDGES) == 15 and sorted(len(f) for f in FACETS) == [3, 4, 4, 4, 5, 5, 5]
assert len(V) - len(EDGES) + len(FACETS) == 2
CUT = FACETS[6]


def f(p):
    return tuple(float(t) for t in p)


def ordered(face, normal):
    """The vertices of a facet in order round its centre."""
    c = [sum(float(v[i]) for v in face) / len(face) for i in range(3)]
    n = [float(t) for t in normal]
    u = [face[0][i] - c[i] for i in range(3)]
    u = [float(t) for t in u]
    w = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]]

    def ang(v):
        d = [float(v[i]) - c[i] for i in range(3)]
        return math.atan2(sum(a * b for a, b in zip(d, w)), sum(a * b for a, b in zip(d, u)))

    return [f(v) for v in sorted(face, key=ang)]


VIEW = (-55, 22)

ALT = ("Two panels in space showing the same solid: a unit cube with one corner cut off by a plane. (a) Its ten "
       "vertices as dots joined by its fifteen edges; the three vertices on the cut are accent dots. (b) Its seven "
       "faces as tinted polygons: three squares, three pentagons and the accent triangle of the cut.")


@figure("c4-cvxs-polytope", size=(FULL, 2.4), panels=2, view=VIEW, alt=ALT)
def polytope(a, b):
    for u, v in EDGES:
        on_cut = 6 in ACT[u] and 6 in ACT[v]
        a.segment3(f(u), f(v), color="accent" if on_cut else "ink", width=0.9 if on_cut else 0.6)
    for v in V:
        a.point(f(v), color="accent" if v in CUT else "ink")
    a.label(f((1, 1, H)), r"(1, 1, \tfrac12)", pos="right", size="footnotesize", color="accent")
    a.label(f((0, 0, 0)), "(0, 0, 0)", pos="below", size="footnotesize")
    a.caption = "10 vertices, 15 edges"
    for i, face in enumerate(FACETS):
        if i == 6:
            b.polygon3(ordered(face, A[i]), fill="accent", k=0.55, opacity=0.9, edge="ink")
        else:
            b.polygon3(ordered(face, A[i]), fill="muted", k=0.85, opacity=0.9, edge="ink")
    b.label(f((0, 0, 0)), "(0, 0, 0)", pos="below", size="footnotesize")
    b.label((Fr(5, 6), Fr(5, 6), Fr(5, 6)), r"x + y + z = \tfrac52", pos="above right", size="footnotesize",
            color="accent")
    b.caption = "7 facets"
