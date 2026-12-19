"""C4, Chapter 5, fig:lpsx-phase-one. Phase one walks to the feasible region of the diet problem, and phase two
walks on its boundary to the optimum.

Phase one adds an artificial variable to each of the three rows of the diet problem in standard form and minimizes
their sum from the basis of the artificials, where x = (0, 0). The program runs the two-phase method of _c4lp with
Dantzig's rule and checks the path of (x1, x2) and of the phase-one cost: (0, 0) with 13, (0, 2) with 3,
(6/5, 8/5) with 1/5 and (3/2, 3/2) with 0, three pivots. The first three points lie outside the region and the
last is a corner of it. Phase two then takes one pivot from (3/2, 3/2) with cost 15/2 to (1, 2) with cost 7."""

from fractions import Fraction as Fr

from _c4 import clip, vertices
from _c4lp import two_phase
from mhb.figlib import WIDE, figure

A = [[2, 1, -1, 0, 0], [1, 1, 0, -1, 0], [1, 3, 0, 0, -1]]
P1, P2 = [], []
STATUS, T, PIV1 = two_phase(A, [4, 3, 6], [3, 2, 0, 0, 0], path1=P1, path2=P2)
assert STATUS == "optimal" and PIV1 == 3 and T.pivots == 1
PATH1 = [(p[1][0], p[1][1], p[2]) for p in P1]
assert PATH1 == [(0, 0, 13), (0, 2, 3), (Fr(6, 5), Fr(8, 5), Fr(1, 5)), (Fr(3, 2), Fr(3, 2), 0)]
PATH2 = [(p[1][0], p[1][1], p[2]) for p in P2]
assert PATH2 == [(Fr(3, 2), Fr(3, 2), Fr(15, 2)), (1, 2, 7)]

H = [[-2, -1], [-1, -1], [-1, -3], [-1, 0], [0, -1]]
CORNERS = sorted(vertices(H, [-4, -3, -6, 0, 0])[0])
X1, Y1 = 4.0, 4.4
REGION = clip([(0, Y1 + 1), *CORNERS, (X1 + 1, 0), (X1 + 1, Y1 + 1)], 0, X1, 0, Y1)
for x, y, _ in PATH1[:3]:
    assert 2 * x + y < 4 or x + y < 3 or x + 3 * y < 6


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("The diet region tinted in the first quadrant. An accent path of three arrows starts at the origin, goes up "
       "to (0, 2), then to (6/5, 8/5) and then to (3/2, 3/2); the sums of the artificial variables there are 13, "
       "3, 1/5 and 0. The first three points lie outside the region. A black arrow then goes from (3/2, 3/2) to the "
       "optimal corner (1, 2).")


@figure("c4-lpsx-phase-one", size=(WIDE, 2.6), alt=ALT)
def phase_one(c):
    c.axes(0, X1, 0, Y1, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], over=0.25)
    c.region(REGION, color="accent", edge=None)
    c.polyline([(0, Y1), *[f(p) for p in CORNERS if p[0] <= X1], (X1, (6 - X1) / 3)], color="muted", width=0.8)
    for (x0, y0, _), (x1, y1, _) in zip(PATH1, PATH1[1:]):
        c.arrow((float(x0), float(y0)), (float(x1), float(y1)), color="accent", width=1.0)
    (a, b, _), (u, v, _) = PATH2
    c.arrow((float(a), float(b)), (float(u), float(v)), color="ink", width=1.0)
    pos = ["below left", "above right", "below", "below right"]
    names = ["13", "3", r"\tfrac15", "0"]
    for (x, y, _), p, n in zip(PATH1, pos, names):
        c.point((float(x), float(y)), label=n, pos=p, color="accent", size="footnotesize")
    c.point((1, 2), label="(1, 2)", pos="above right")
    c.text((0.15, 0.9), "phase one", pos="right", size="footnotesize", color="accent")
    c.text((1.5, 1.85), "phase two", pos="right", size="footnotesize")
    c.text((2.2, 3.4), "feasible region", pos="right", size="footnotesize")
