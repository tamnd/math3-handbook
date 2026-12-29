"""G24, Chapter 5, fig:tcc-four-circles: the incircle and the three excircles of a triangle.

The program computes the incentre and the three excentres from the formulas of the kit, and asserts that each of the
four circles is at the distance of its radius from each of the three side lines. It asserts that the incircle touches
the three sides at inner points, and that the excircle opposite A touches the side BC at an inner point and the lines
CA and AB outside the sides (and so for B and C). It also asserts that I_b, A, I_c are collinear.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, excircle, foot, incircle, orient, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(5.0, 4.6, 4.2)
I, r = incircle(A, B, C)
EX = [excircle(A, B, C), excircle(B, C, A), excircle(C, A, B)]
(Ia, ra), (Ib, rb), (Ic, rc) = EX
SIDES = [(B, C), (C, A), (A, B)]
V_NAME = {id(A): "A", id(B): "B", id(C): "C"}


def param(P, X, Y):
    """The number t with P = X + t (Y - X), for P on the line XY."""
    return float((P - X) @ (Y - X)) / float((Y - X) @ (Y - X))


for centre, rad in [(I, r)] + EX:
    for X, Y in SIDES:
        assert np.isclose(dist(centre, foot(centre, X, Y)), rad)
for X, Y in SIDES:
    assert 0 < param(foot(I, X, Y), X, Y) < 1
for k, (centre, rad) in enumerate(EX):
    for j, (X, Y) in enumerate(SIDES):
        t = param(foot(centre, X, Y), X, Y)
        assert (0 < t < 1) if j == k else not (0 <= t <= 1)
assert abs(orient(Ib, A, Ic)) < 1e-9 and abs(orient(Ic, B, Ia)) < 1e-9 and abs(orient(Ia, C, Ib)) < 1e-9

ALT = ("A triangle ABC with its three side lines drawn in full. The incircle with the centre I lies inside the "
       "triangle. Three larger circles with the centres I_a, I_b and I_c lie outside it. The circle with the centre I_a "
       "touches the side BC and the lines CA and AB beyond C and B; the other two lie in the same way at B and at C.")


@figure("g24-tcc-four-circles", size=(3.4, 3.4), alt=ALT)
def four(cv):
    pts = [I + r * np.array([1, 1]), I - r * np.array([1, 1])]
    for centre, rad in EX:
        pts += [centre + rad * np.array([1, 1]), centre - rad * np.array([1, 1])]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    cv.view(min(xs) - 0.3, max(xs) + 0.3, min(ys) - 0.3, max(ys) + 0.3)
    for X, Y in SIDES:
        cv.line(X, Y, color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.circle(I, r, color="ink", width=0.8)
    for centre, rad in EX:
        cv.circle(centre, rad, color="accent", width=0.8)
    for V, P, Q in [(A, B, C), (B, C, A), (C, A, B)]:
        u = (V - P) / dist(V, P) + (V - Q) / dist(V, Q)
        cv.point(V)
        pos = -20.0 if V is C else float(np.degrees(np.arctan2(u[1], u[0])))
        cv.label(V, V_NAME[id(V)], pos=pos, gap=7.0)
    cv.point(I, "I", pos=90)
    cv.point(Ia, "I_a", pos=-90)
    cv.point(Ib, "I_b", pos=0)
    cv.point(Ic, "I_c", pos=180)
