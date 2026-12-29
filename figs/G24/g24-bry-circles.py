"""G24, Chapter 9, fig:bry-circles: the circumcircle, the incircle and the nine-point circle of one triangle.

The program computes the three circles. It asserts that the nine-point circle passes through the midpoints of the
sides and the feet of the altitudes, that IE is perpendicular to CA at the touch point E, and that |AE| = s - a, so
that the power of A with respect to the incircle is (s - a)^2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (circumcircle, dist, feet_of_altitudes, incircle, midpoint, nine_point_centre, pt,  # noqa: E402
                    right_mark, sides, touch_points, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(5.0, 4.5, 2.8)
a, b, c = sides(A, B, C)
s = (a + b + c) / 2
O, R = circumcircle(A, B, C)
I, r = incircle(A, B, C)
N = nine_point_centre(A, B, C)
_, E, _ = touch_points(I, A, B, C)
for X in (midpoint(B, C), midpoint(C, A), midpoint(A, B), *feet_of_altitudes(A, B, C)):
    assert np.isclose(dist(N, X), R / 2)
assert np.isclose(dist(I, E), r)
assert np.isclose(dist(A, E), s - a)
assert np.isclose(dist(A, I) ** 2 - r ** 2, (s - a) ** 2)
assert a * a < b * b + c * c and b * b < c * c + a * a and c * c < a * a + b * b

ALT = ("An acute triangle ABC with the base BC horizontal. The circumcircle passes through the three vertices and is "
       "drawn in grey. The incircle with the centre I touches the three sides, and the nine-point circle, drawn in "
       "colour, passes through the midpoints of the sides. The tangent segment from A to the touch point E on CA is "
       "drawn thick, with the radius IE and a right-angle mark at E.")


@figure("g24-bry-circles", size=(3.0, 3.0), alt=ALT)
def circles(cv):
    cv.circle(O, R, color="muted", width=0.7)
    cv.circle(N, R / 2, color="accent", width=1.0)
    cv.circle(I, r, color="ink", width=0.8)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(A, E, color="ink", width=1.8)
    cv.segment(I, E, color="ink", width=0.6)
    right_mark(cv, E, I, C)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=200)
    cv.point(C, "C", pos=-20)
    cv.point(I, "I", pos=-90)
    cv.point(E, "E", pos=20)
