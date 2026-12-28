"""G24, Chapter 3, fig:rax-orthogonal: the circle orthogonal to three circles.

Three circles with centres that are not collinear and with the radical centre R outside all three. The program asserts
that R has the same positive power p for the three circles, that the six points of contact of the tangents from R are
on the circle with centre R and radius sqrt(p), and that this circle is orthogonal to each of the three circles, in the
form |O R|^2 = r^2 + p.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, orient, pt, tangent_points  # noqa: E402
from g24rax import power, radical_centre  # noqa: E402

from mhb.figlib import figure  # noqa: E402

CIRCLES = [(pt(0.0, 0.0), 0.9), (pt(3.6, 0.3), 1.1), (pt(1.5, 3.0), 0.75)]
assert abs(orient(*(c[0] for c in CIRCLES))) > 1.0
R = radical_centre(*CIRCLES)
P = [power(R, c) for c in CIRCLES]
assert np.allclose(P, P[0]) and P[0] > 0
SIGMA = float(np.sqrt(P[0]))
TOUCH = []
for O, r in CIRCLES:
    assert np.isclose(dist(O, R) ** 2, r * r + SIGMA * SIGMA)
    for T in tangent_points(R, (O, r)):
        assert np.isclose(dist(R, T), SIGMA)
        assert np.isclose(float((T - O) @ (T - R)), 0.0)
        TOUCH.append(T)

ALT = ("Three circles with centres at the corners of a triangle, and their radical centre R between them, outside all "
       "three. From R, six tangents go to the circles. A dashed circle with centre R passes through the six points of "
       "contact and crosses each of the three circles at right angles.")


@figure("g24-rax-orthogonal", size=(3.0, 3.0), alt=ALT)
def orthogonal_fig(cv):
    for k, (O, r) in enumerate(CIRCLES):
        cv.circle(O, r, color="ink", width=0.8)
        cv.point(O, f"O_{k + 1}", pos=90 if k == 2 else -90)
    cv.circle(R, SIGMA, color="accent", width=0.9, dash="dashed")
    for T in TOUCH:
        cv.segment(R, T, color="muted", width=0.5)
        cv.point(T)
    cv.point(R, "R", pos=-90)
