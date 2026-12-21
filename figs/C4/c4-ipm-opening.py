"""C4, Chapter 9, fig:ipm-opening. Two roads to the optimal vertex (1, 2) of the diet problem of Chapter 5.

The diet problem in standard form has A = [[2, 1, -1, 0, 0], [1, 1, 0, -1, 0], [1, 3, 0, 0, -1]], b = (4, 3, 6) and
c = (3, 2, 0, 0, 0). The program computes points of the central path x_j s_j = mu by the Newton steps of
_c4ipm.central_point and checks that they are feasible and that they come down to (1, 2) as mu goes to 0: at mu = 1
the point is (0.998, 3.643), and at mu = 10^-3 it is within 2 10^-3 of (1, 2). The feasible region has no bounded
interior, and the path goes off to infinity as mu grows. It runs Mehrotra's method of _c4ipm from x = s = e, y = 0
(TestDiet): the start (1, 1) is not feasible, the next point is (0.963, 1.940), and after 6 steps the gap is below
10^-8. The simplex path of Chapter 5 goes (6, 0), (3/2, 3/2), (1, 2) along the edges."""

import numpy as np

from _c4 import clip
from _c4ipm import DIET, central_point, primal_dual
from mhb.figlib import WIDE, figure

A, B, C = DIET
CORNERS = [(0, 4), (1, 2), (1.5, 1.5), (6, 0)]
X1, Y1 = 7.0, 5.0
REGION = clip([(0, Y1 + 1), *CORNERS, (X1 + 1, 0), (X1 + 1, Y1 + 1)], 0, X1, 0, Y1)

MUS = np.geomspace(2.0, 1e-4, 80)
PATH = []
for mu in MUS:
    x, y, s = central_point(A, B, C, mu)
    assert np.all(x > 0) and np.all(s > 0) and np.linalg.norm(A @ x - B) < 1e-9
    assert np.max(np.abs(x * s - mu)) < 1e-9 * max(1, mu)
    PATH.append((float(x[0]), float(x[1])))
x1, _, _ = central_point(A, B, C, 1.0)
assert abs(x1[0] - 0.998) < 1e-3 and abs(x1[1] - 3.643) < 1e-3
x3, _, _ = central_point(A, B, C, 1e-3)
assert abs(x3[0] - 1) < 2e-3 and abs(x3[1] - 2) < 2e-3
PATH = [p for p in PATH if p[1] <= Y1]

RUN = primal_dual(A, B, C)
assert len(RUN) - 1 == 6 and abs(C @ RUN[-1][0] - B @ RUN[-1][1]) < 1e-8
IT = [(float(r[0][0]), float(r[0][1])) for r in RUN]
assert IT[0] == (1, 1) and 2 * 1 + 1 < 4                     # the start breaks 2x + y >= 4
assert abs(IT[1][0] - 0.963) < 1e-3 and abs(IT[1][1] - 1.940) < 1e-3
assert abs(IT[-1][0] - 1) < 1e-9 and abs(IT[-1][1] - 2) < 1e-9

ALT = ("The first quadrant with the tinted, unbounded region of feasible diets, whose corners are (0, 4), (1, 2), "
       "(3/2, 3/2) and (6, 0). An accent curve, the central path, comes down from the top of the picture near "
       "x = 1.5, bends left to about x = 0.8 at y = 3, and ends at the corner (1, 2). Black dots are the iterates of "
       "the primal-dual method: the first at (1, 1), outside the region, the second near (0.96, 1.94), and the rest "
       "on top of (1, 2). A dashed black arrow along the lower boundary, from (6, 0) through (3/2, 3/2) to (1, 2), is "
       "the path of the simplex method.")


@figure("c4-ipm-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.axes(0, X1, 0, Y1, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4], over=0.3)
    c.region(REGION, color="accent", edge=None)
    c.polyline([(0, Y1), *CORNERS, (X1, 0)], color="muted", width=0.6)
    c.polyline([(6, 0), (1.5, 1.5), (1, 2)], color="ink", width=0.9, dash="dashed", arrow="->")
    c.point((1.5, 1.5), r=1.2)
    c.curve(PATH, color="accent")
    c.polyline(IT, color="ink", width=0.6)
    for p in IT[:3]:
        c.point(p, color="ink", r=1.5)
    c.point((1, 2), label="(1, 2)", pos="right", color="accent")
    c.label((1, 1), r"x_0", pos="below", color="ink", size="footnotesize")
    c.label((0.97, 1.3), r"\text{primal-dual}", pos="left", size="footnotesize", halo=True)
    c.label((3.6, 0.95), r"\text{simplex}", pos="above right", size="footnotesize", halo=True)
    c.label(PATH[12], r"\text{central path}", pos="right", color="accent", size="footnotesize", halo=True)
    c.point((6, 0), label="(6, 0)", pos="above")
