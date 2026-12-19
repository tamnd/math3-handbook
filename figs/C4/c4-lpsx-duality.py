"""C4, Chapter 5, fig:lpsx-duality. A linear program and its dual meet at the same value.

The primal problem is: minimize 2x1 + 3x2 subject to x1 + x2 >= 2, x1 + 3x2 >= 3 and x >= 0. Its dual is: maximize
2y1 + 3y2 subject to y1 + y2 <= 2, y1 + 3y2 <= 3 and y >= 0. The program finds the vertices of both regions by the
enumeration of active sets, checks the costs there (6, 9/2, 6 for the primal and 0, 3, 9/2, 4 for the dual), and
solves both problems by the tableau simplex method of _c4lp. Both optimal values are 9/2, at x = (3/2, 1/2) and at
y = (3/2, 1/2), and the pair satisfies complementary slackness: both primal constraints are tight and both dual
variables are positive, both dual constraints are tight and both primal variables are positive."""

from fractions import Fraction as Fr

from _c4 import clip, vertices
from _c4lp import Tableau, two_phase
from mhb.figlib import FULL, figure

H = Fr(1, 2)
PRIMAL = sorted(vertices([[-1, -1], [-1, -3], [-1, 0], [0, -1]], [-2, -3, 0, 0])[0])
DUAL = sorted(vertices([[1, 1], [1, 3], [-1, 0], [0, -1]], [2, 3, 0, 0])[0])
assert PRIMAL == [(0, 2), (3 * H, H), (3, 0)]
assert DUAL == [(0, 0), (0, 1), (3 * H, H), (2, 0)]
assert [2 * x + 3 * y for x, y in PRIMAL] == [6, 9 * H, 6]
assert [2 * x + 3 * y for x, y in DUAL] == [0, 3, 9 * H, 4]
ST, TP, _ = two_phase([[1, 1, -1, 0], [1, 3, 0, -1]], [2, 3], [2, 3, 0, 0])
TD = Tableau([[1, 1, 1, 0], [1, 3, 0, 1]], [2, 3], [-2, -3, 0, 0], [2, 3])
assert ST == "optimal" and TD.solve() == "optimal"
assert TP.value() == 9 * H == -TD.value() and TP.point()[:2] == [3 * H, H] == TD.point()[:2]
X, Y = TP.point(), TD.point()
assert all(X[2 + i] * Y[i] == 0 and Y[2 + i] * X[i] == 0 for i in range(2))


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("Two panels. (a) The primal region in the (x1, x2) plane, unbounded and tinted, with corners (0, 2), "
       "(3/2, 1/2) and (3, 0); the dashed accent line 2x1 + 3x2 = 9/2 touches it at (3/2, 1/2). (b) The dual region "
       "in the (y1, y2) plane, a tinted quadrilateral with corners (0, 0), (0, 1), (3/2, 1/2) and (2, 0); the dashed "
       "accent line 2y1 + 3y2 = 9/2 touches it at (3/2, 1/2). Both optimal values are 9/2.")


@figure("c4-lpsx-duality", size=(FULL, 2.2), panels=2, alt=ALT)
def duality(a, b):
    a.axes(0, 3.6, 0, 2.6, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3], yticks=[1, 2], over=0.25)
    a.region(clip([(0, 4), *PRIMAL, (5, 0), (5, 4)], 0, 3.6, 0, 2.6), color="accent", edge=None)
    a.polyline([(0, 2.6), *[f(p) for p in PRIMAL], (3.6, 0)], color="ink", width=0.8)
    a.segment((0, 1.5), (2.25, 0), color="accent", width=0.9, dash="dashed")
    a.point((1.5, 0.5), label=r"(\tfrac32, \tfrac12)", pos="above right", color="accent")
    a.label((2.0, 1.9), r"\min\ 2x_1 + 3x_2 = \tfrac92", pos="center", size="footnotesize", halo=True)
    a.caption = "the primal problem"
    b.axes(0, 3.6, 0, 2.6, xlabel="y_1", ylabel="y_2", xticks=[1, 2, 3], yticks=[1, 2], over=0.25)
    b.region([f(p) for p in [(0, 0), (2, 0), (3 * H, H), (0, 1)]], color="accent", edge="ink")
    b.segment((0, 1.5), (2.25, 0), color="accent", width=0.9, dash="dashed")
    b.point((1.5, 0.5), label=r"(\tfrac32, \tfrac12)", pos="above right", color="accent")
    b.label((2.0, 1.9), r"\max\ 2y_1 + 3y_2 = \tfrac92", pos="center", size="footnotesize")
    b.caption = "the dual problem"
