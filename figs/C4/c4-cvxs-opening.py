"""C4, Chapter 1, fig:cvxs-opening. The diet problem with two foods: its feasible region is cut out by three
half-planes and the two sign conditions, and the cheapest diet is a corner of it.

The demands are 2x + y >= 4, x + y >= 3 and x + 3y >= 6, with x, y >= 0. The program finds the corners (0, 4),
(1, 2), (3/2, 3/2) and (6, 0) by the enumeration of active sets in exact arithmetic, checks that the cost 3x + 2y
is 8, 7, 15/2 and 18 at them, and draws the cost line 3x + 2y = 7 through the cheapest corner (1, 2)."""

from fractions import Fraction

from _c4 import clip, vertices
from mhb.figlib import WIDE, figure

A = [[-2, -1], [-1, -1], [-1, -3], [-1, 0], [0, -1]]      # the demands and the signs, as Ax <= b
B = [-4, -3, -6, 0, 0]
V, _ = vertices(A, B)
CORNERS = sorted(V)
assert CORNERS == [(0, 4), (1, 2), (Fraction(3, 2), Fraction(3, 2)), (6, 0)], CORNERS
COST = [3 * x + 2 * y for x, y in CORNERS]
assert COST == [8, 7, Fraction(15, 2), 18], COST
BEST = CORNERS[COST.index(min(COST))]
assert BEST == (1, 2)

X1, Y1 = 7.0, 5.0
REGION = clip([(0, Y1 + 1), *CORNERS, (X1 + 1, 0), (X1 + 1, Y1 + 1)], 0, X1, 0, Y1)

ALT = ("The first quadrant with three lines: 2x + y = 4, x + y = 3 and x + 3y = 6. The region above all three "
       "lines is tinted; its corners (0, 4), (1, 2), (3/2, 3/2) and (6, 0) are marked. A dashed accent line "
       "3x + 2y = 7 touches the region only at the corner (1, 2).")


@figure("c4-cvxs-opening", size=(WIDE, 2.7), alt=ALT)
def opening(c):
    c.axes(0, X1, 0, Y1, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4], over=0.3)
    c.region(REGION, color="accent", edge=None)
    c.segment((0, 4), (2, 0), color="ink", width=0.7)
    c.segment((0, 3), (3, 0), color="ink", width=0.7)
    c.segment((0, 2), (6, 0), color="ink", width=0.7)
    c.polyline([(0, Y1), *[(float(x), float(y)) for x, y in CORNERS], (X1, 0)], color="accent", width=1.2)
    c.segment((0, 3.5), (7 / 3, 0), color="accent", width=0.8, dash="dashed")
    c.label((0.55, 2.9), "2x + y = 4", pos="right", size="footnotesize")
    c.label((2.35, 0.65), "x + y = 3", pos="right", size="footnotesize")
    c.label((4.2, 0.6), "x + 3y = 6", pos="above right", size="footnotesize")
    c.label((-0.1, 3.5), "3x + 2y = 7", pos="left", size="footnotesize", color="accent")
    c.point((0, 4), label="(0, 4)", pos="right")
    c.point((1, 2), label="(1, 2)", pos="above right", color="accent")
    c.point((1.5, 1.5), label=r"(\tfrac32, \tfrac32)", pos="above right")
    c.point((6, 0), label="(6, 0)", pos="above")
    c.text((4.6, 3.4), "feasible diets", size="footnotesize")
