"""C4, Chapter 5, fig:lpsx-degenerate. A degenerate vertex lies on more active constraints than the dimension.

(a) In the plane, the square 0 <= x, y <= 1 with the extra constraint x + y <= 2: the corner (1, 1) lies on three
lines, and any two of them fix it. (b) In space, the square pyramid z >= 0, z <= 2x, z <= 2(1 - x), z <= 2y,
z <= 2(1 - y): its apex (1/2, 1/2, 1) lies on four planes, and any three of them fix it. The program finds the
vertices by the enumeration of active sets, checks the active sets (3 rows at (1, 1), 4 rows at the apex, 2 or 3 rows
at the other vertices), and counts the sets of rows of full rank that fix the degenerate vertex: 3 in the plane and
4 in space. In standard form each of these sets is a basis, so several bases name one vertex, and a pivot between
two of them moves nowhere."""

from fractions import Fraction as Fr
from itertools import combinations

from _c4 import active, solve, vertices
from mhb.figlib import FULL, Camera, figure

A2 = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1]]
B2 = [1, 0, 1, 0, 2]
V2, _ = vertices(A2, B2)
assert sorted(V2) == [(0, 0), (0, 1), (1, 0), (1, 1)]
assert active(A2, B2, (1, 1)) == {0, 2, 4}

A3 = [[0, 0, -1], [-2, 0, 1], [2, 0, 1], [0, -2, 1], [0, 2, 1]]
B3 = [0, 0, 2, 0, 2]
V3, _ = vertices(A3, B3)
H = Fr(1, 2)
APEX = (H, H, 1)
assert sorted(V3) == [(0, 0, 0), (0, 1, 0), (H, H, 1), (1, 0, 0), (1, 1, 0)]
assert active(A3, B3, APEX) == {1, 2, 3, 4}
assert all(len(active(A3, B3, v)) == 3 for v in V3 if v != APEX)


def bases(A, B, v):
    """The sets of n active rows of A whose square system has the unique solution v."""
    n = len(v)
    act = sorted(active(A, B, v))
    return [s for s in combinations(act, n) if solve([A[i] for i in s], [B[i] for i in s]) == tuple(v)]


assert len(bases(A2, B2, (1, 1))) == 3 and len(bases(A3, B3, APEX)) == 4


def f(p):
    return tuple(float(t) for t in p)


BASE = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
VIEW = (-60, 20)

ALT = ("Two panels. (a) A unit square tinted in the plane with the line x + y = 2 drawn through its corner (1, 1); "
       "three lines meet at that accent corner. (b) A square pyramid in space with base the unit square and apex "
       "(1/2, 1/2, 1); its four triangular faces meet at the accent apex, so four planes pass through it.")


@figure("c4-lpsx-degenerate", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def degenerate(a, b):
    a.axes(0, 2.2, 0, 2.2, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2], over=0.2)
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", edge="ink")
    a.segment((1, -0.1), (1, 2.1), color="muted", width=0.5)
    a.segment((-0.1, 1), (2.1, 1), color="muted", width=0.5)
    a.segment((0.1, 1.9), (1.9, 0.1), color="muted", width=0.7)
    a.label((1.75, 0.25), "x + y = 2", pos="right", size="footnotesize", color="muted")
    a.point((1, 1), label=r"(1, 1)", pos="above right", color="accent")
    a.caption = "three lines, 3 bases"
    b.camera = Camera(*VIEW)
    for i in range(4):
        b.polygon3([f(BASE[i]), f(BASE[(i + 1) % 4]), f(APEX)], fill="accent", k=0.75, opacity=0.85, edge="ink")
    b.point(f(APEX), label=r"(\tfrac12, \tfrac12, 1)", pos="above", color="accent")
    b.label(f((0, 0, 0)), "(0, 0, 0)", pos="below", size="footnotesize")
    b.caption = "four planes, 4 bases"
