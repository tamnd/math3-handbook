"""G24, Chapter 3, fig:rax-axis: the radical axis of two circles in three positions.

(a) Two circles that meet at X and Y. (b) Two circles that touch at T. (c) Two circles with no common point. In each
panel the program computes the radical axis from the formula of lem:rax-difference and asserts that it is
perpendicular to the line of the centres, that two of its points have equal powers, that it passes through X and Y in
(a) and through T in (b), and that in (c) its point K on the line of centres is outside both circles.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circles_meet, dist, perp, pt  # noqa: E402
from g24rax import power, radical_axis  # noqa: E402

from mhb.figlib import figure  # noqa: E402

CASES = [
    ((pt(0, 0), 1.3), (pt(1.75, 0.0), 0.95)),
    ((pt(0, 0), 1.2), (pt(2.05, 0.0), 0.85)),
    ((pt(0, 0), 1.1), (pt(2.75, 0.0), 0.7)),
]
AXES = []
for k, (c1, c2) in enumerate(CASES):
    K, K2 = radical_axis(c1, c2)
    assert np.isclose(power(K, c1), power(K, c2)) and np.isclose(power(K2, c1), power(K2, c2))
    assert np.isclose((K2 - K) @ (c2[0] - c1[0]), 0.0)
    pts = circles_meet(c1, c2)
    assert len(pts) == [2, 1, 0][k]
    for X in pts:
        assert np.isclose(power(X, c1), 0.0) and np.isclose(power(X, c2), 0.0)
        assert abs(float((X - K) @ (c2[0] - c1[0]))) < 1e-9
    if k == 2:
        assert power(K, c1) > 0 and power(K, c2) > 0
    AXES.append((K, pts))

ALT = ("Three panels, each with two circles, their centres joined by a thin line, and the radical axis as a dashed "
       "vertical line perpendicular to the line of centres. (a) The circles meet at X and Y, and the axis "
       "passes through X and Y. (b) The circles touch at T, and the axis is the common tangent at T. (c) The circles "
       "have no common point, and the axis meets the line of centres at K and passes between them without meeting "
       "either circle.")


@figure("g24-rax-axis", size=(5.3, 2.2), panels=3, alt=ALT)
def axis_fig(a, b, c):
    names = [("X", "Y"), ("T",), ()]
    for cv, (c1, c2), (K, pts), nm in zip((a, b, c), CASES, AXES, names):
        (O1, r1), (O2, r2) = c1, c2
        cv.circle(O1, r1, color="ink", width=0.8)
        cv.circle(O2, r2, color="ink", width=0.8)
        cv.segment(O1, O2, color="muted", width=0.5)
        cv.point(O1, "O_1", pos=-110)
        cv.point(O2, "O_2", pos=-70)
        u = perp((O2 - O1) / dist(O1, O2))
        cv.segment(K - 1.45 * u, K + 1.45 * u, color="accent", width=0.9, dash="dashed")
        cv.right_angle(K, O2, K + u)
        if len(pts) == 2:
            X, Y = sorted(pts, key=lambda P: -P[1])
            cv.point(X, nm[0], pos=-8)
            cv.point(Y, nm[1], pos=8)
        elif len(pts) == 1:
            cv.point(pts[0], nm[0], pos=135)
        else:
            cv.point(K, "K", pos=-45)
    a.caption = "two common points"
    b.caption = "one common point"
    c.caption = "no common point"
