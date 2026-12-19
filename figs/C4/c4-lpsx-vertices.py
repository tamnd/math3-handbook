"""C4, Chapter 5, fig:lpsx-vertices. The simplex method walks along edges from vertex to vertex.

The polytope is the cut cube of Chapter 1: 0 <= x, y, z <= 1 and 2x + 2y + 2z <= 5. The program maximizes
x + 2y + 3z by the tableau simplex method of _c4lp (it minimizes -x - 2y - 3z in standard form with four slack
variables) from the slack basis at the origin, once with Dantzig's rule and once with Bland's rule. It checks the two
paths: Dantzig's rule goes (0, 0, 0), (0, 0, 1), (0, 1, 1), (1/2, 1, 1) in 3 pivots, and Bland's rule goes (0, 0, 0),
(1, 0, 0), (1, 1, 0), (1, 1, 1/2), (1/2, 1, 1) in 4 pivots. Both end at the value 11/2, and the program checks that
each step joins two vertices with two common active constraints, so that each step runs along an edge."""

from fractions import Fraction as Fr
from itertools import combinations

from _c4 import active, vertices
from _c4lp import Tableau
from mhb.figlib import FULL, figure

H = Fr(1, 2)
A = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [2, 2, 2]]
B = [1, 0, 1, 0, 1, 0, 5]
V, _ = vertices(A, B)
ACT = {v: active(A, B, v) for v in V}
EDGES = [(u, v) for u, v in combinations(V, 2) if len(ACT[u] & ACT[v]) == 2]
SA = [[1, 0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 1, 0], [2, 2, 2, 0, 0, 0, 1]]


def walk(rule):
    t, path = Tableau(SA, [1, 1, 1, 5], [-1, -2, -3, 0, 0, 0, 0], [3, 4, 5, 6]), []
    assert t.solve(rule, path=path) == "optimal" and t.value() == -11 * H
    return [tuple(p[1][:3]) for p in path], t.pivots


DANTZIG, ND = walk("dantzig")
BLAND, NB = walk("bland")
assert DANTZIG == [(0, 0, 0), (0, 0, 1), (0, 1, 1), (H, 1, 1)] and ND == 3
assert BLAND == [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, H), (H, 1, 1)] and NB == 4
for path in (DANTZIG, BLAND):
    assert all((u, v) in EDGES or (v, u) in EDGES for u, v in zip(path, path[1:]))


def f(p):
    return tuple(float(t) for t in p)


VIEW = (-55, 22)

ALT = ("Two copies of a unit cube with one corner cut off, drawn as ten vertices and fifteen edges. (a) Accent arrows "
       "along three edges from the origin up to (0, 0, 1), across to (0, 1, 1) and on to (1/2, 1, 1): Dantzig's rule, "
       "3 pivots. (b) Accent arrows along four edges from the origin to (1, 0, 0), (1, 1, 0), (1, 1, 1/2) and "
       "(1/2, 1, 1): Bland's rule, 4 pivots. Both paths end at the same vertex.")


@figure("c4-lpsx-vertices", size=(FULL, 2.4), panels=2, view=VIEW, alt=ALT)
def walks(a, b):
    for c, path, cap in ((a, DANTZIG, "Dantzig's rule, 3 pivots"), (b, BLAND, "Bland's rule, 4 pivots")):
        for u, v in EDGES:
            c.segment3(f(u), f(v), color="muted", width=0.5)
        for v in V:
            c.point(f(v), r=1.2, color="muted")
        for u, v in zip(path, path[1:]):
            c.arrow3(f(u), f(v), color="accent", width=1.1)
        c.point(f(path[0]), label="(0, 0, 0)", pos="below", size="footnotesize")
        c.point(f(path[-1]), label=r"(\tfrac12, 1, 1)", pos="above", color="accent", size="footnotesize")
        c.caption = cap
