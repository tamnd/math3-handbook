"""G24, Chapter 7, fig:lgt-symmedian: the median, the symmedian and the tangents at B and C.

B = (-1, 0) and C = (1, 0). The program computes the circumcircle, the point T where the tangents at B and C meet, and
the point S where AT meets BC. It asserts that the tangents pass through T, that BS/SC = c^2/b^2, that AS and AM make
equal angles with AB and AC, and the side of BC on which T lies: opposite to A in (a), where A is acute, and the same
side in (b), where A is obtuse.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, angle_mark, circumcircle, dist, line_meet, midpoint, pt, sides,  # noqa: E402
                    tangent_dir)

from mhb.figlib import figure  # noqa: E402

B, C = pt(-1.0, 0.0), pt(1.0, 0.0)


def picture(c, A, acute):
    a, b, cc = sides(A, B, C)
    O, R = circumcircle(A, B, C)
    assert (angle(B, A, C) < 90) == acute
    T = line_meet(B, B + tangent_dir((O, R), B), C, C + tangent_dir((O, R), C))
    S = line_meet(A, T, B, C)
    M = midpoint(B, C)
    assert np.isclose(dist(B, S) / dist(S, C), cc ** 2 / b ** 2)
    assert np.isclose(angle(B, A, S), angle(M, A, C))
    assert (A[1] * T[1] < 0) == acute
    c.circle(O, R, color="muted", width=0.6)
    c.polygon([A, B, C], color="ink", width=1.0)
    c.segment(B, T, color="muted", width=0.7)
    c.segment(C, T, color="muted", width=0.7)
    c.segment(A, M, color="ink", width=0.7, dash="dashed")
    c.segment(A if acute else S, T, color="accent", width=0.9)
    U, W = (S, M) if acute else (M, S)
    assert angle(B, A, U) + angle(U, A, W) + angle(W, A, C) < 180
    assert np.isclose(angle(B, A, U), angle(W, A, C))
    angle_mark(c, A, B, U, r=15)
    angle_mark(c, A, W, C, r=15)
    c.point(A, "A", pos=90 if acute else 40)
    c.point(B, "B", pos=180)
    c.point(C, "C", pos=0)
    c.point(M, "M", pos=-60 if acute else -110)
    c.point(S, "S", pos=-120 if acute else -60)
    c.point(T, "T", pos=-90 if acute else 90)


ALT = ("Two panels, each a triangle ABC in its circumcircle with the base BC across the middle. The tangents to the "
       "circle at B and C meet at T. A dashed segment joins A to the midpoint M of BC, and a coloured line joins A "
       "to T and crosses BC at S; equal marks at A show that AS and AM make equal angles with AB and AC. In (a) the "
       "angle at A is acute, A is high on the circle to the left and T is below BC. In (b) the angle at A is "
       "obtuse, A is near BC, and T is above A.")


@figure("g24-lgt-symmedian", size=(4.8, 3.0), panels=2, alt=ALT)
def symmedian(a, b):
    picture(a, pt(-0.8, 1.9), True)
    a.caption = "$A$ acute"
    picture(b, pt(0.3, 0.5), False)
    b.caption = "$A$ obtuse"
