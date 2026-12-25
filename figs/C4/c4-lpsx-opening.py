"""C4, Chapter 5, fig:lpsx-opening. The diet problem: the level lines of the cost slide across the feasible region
until the last one touches it at the optimal vertex (1, 2).

The demands are 2x + y >= 4, x + y >= 3 and x + 3y >= 6, with x, y >= 0, and the cost is 3x + 2y. The program finds
the vertices by the enumeration of active sets, checks that the costs there are 8, 7, 15/2 and 18, and runs the
tableau simplex method of _c4lp from the vertex (6, 0) to check that it stops at (1, 2) with the cost 7. The level
lines 3x + 2y = 5, 7, 10, 13 and 16 are drawn; the first misses the region, and the second touches it at one point."""

from fractions import Fraction

from _c4 import clip, vertices
from _c4lp import Tableau
from mhb.figlib import WIDE, figure

A = [[-2, -1], [-1, -1], [-1, -3], [-1, 0], [0, -1]]
B = [-4, -3, -6, 0, 0]
CORNERS = sorted(vertices(A, B)[0])
assert CORNERS == [(0, 4), (1, 2), (Fraction(3, 2), Fraction(3, 2)), (6, 0)]
assert [3 * x + 2 * y for x, y in CORNERS] == [8, 7, Fraction(15, 2), 18]
T = Tableau([[2, 1, -1, 0, 0], [1, 1, 0, -1, 0], [1, 3, 0, 0, -1]], [4, 3, 6], [3, 2, 0, 0, 0], [0, 2, 3])
assert T.solve() == "optimal" and T.point()[:2] == [1, 2] and T.value() == 7

X1, Y1 = 7.0, 5.0
REGION = clip([(0, Y1 + 1), *CORNERS, (X1 + 1, 0), (X1 + 1, Y1 + 1)], 0, X1, 0, Y1)
LEVELS = [5, 7, 10, 13, 16]
for k in LEVELS:
    assert (min(3 * x + 2 * y for x, y in CORNERS) <= k) == (k >= 7)


def level(k):
    """The part of the line 3x + 2y = k inside the box [0, X1] x [0, Y1]."""
    pts = [(0, k / 2), (k / 3, 0), (X1, (k - 3 * X1) / 2), ((k - 2 * Y1) / 3, Y1)]
    pts = [p for p in pts if -1e-9 <= p[0] <= X1 + 1e-9 and -1e-9 <= p[1] <= Y1 + 1e-9]
    return sorted(set(pts))[0], sorted(set(pts))[-1]


ALT = ("The first quadrant with the tinted region of feasible diets, bounded below by three lines; its corners (0, "
       "4), (1, 2), (3/2, 3/2) and (6, 0) are marked. Five parallel lines of slope -3/2, four of them grey, are the "
       "costs 5, 7, 10, 13 and 16. The line of cost 5 misses the region, and the accent line of cost 7 touches it "
       "only at the corner (1, 2). An arrow shows the direction in which the cost falls.")


@figure("c4-lpsx-opening", size=(WIDE, 2.7), alt=ALT)
def opening(c):
    c.axes(0, X1, 0, Y1, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4], over=0.3)
    c.region(REGION, color="accent", edge=None)
    c.polyline([(0, Y1), *[(float(x), float(y)) for x, y in CORNERS], (X1, 0)], color="accent", width=1.2)
    for k in LEVELS:
        p, q = level(k)
        if k == 7:
            c.segment(p, q, color="accent", width=0.9, dash="dashed")
        else:
            c.segment(p, q, color="muted", width=0.5)
        c.label(((k - 0.8) / 3, 0.4), f"{k}", pos="right", size="footnotesize",
                color="accent" if k == 7 else "muted", halo=True)
    c.arrow((4.6, 3.9), (3.9, 3.433), color="ink", width=0.6)
    c.text((4.75, 4.05), "cost falls", pos="right", size="footnotesize")
    c.point((0, 4), label="(0, 4)", pos="above right", halo=True)
    c.point((1, 2), label="(1, 2)", pos="below left", color="accent", halo=True)
    c.point((1.5, 1.5), label=r"(\tfrac32, \tfrac32)", pos="below left", halo=True)
    c.point((6, 0), label="(6, 0)", pos="above right")
