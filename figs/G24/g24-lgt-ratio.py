"""G24, Chapter 7, fig:lgt-ratio: the ratio lemma for a point D inside the side BC and for a point D beyond C.

In both panels the program computes D on the line BC and the foot F of the altitude from A. It asserts the ratio
lemma |BD|/|DC| = |AB| sin BAD / (|AC| sin DAC), that the angles at A add up to BAC in (a), and that
BAD = BAC + CAD in (b).
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, angle_mark, dist, foot, pt, right_mark  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(0.75, 1.5), pt(0.0, 0.0), pt(2.0, 0.0)


def s(X, V, Y):
    return math.sin(math.radians(angle(X, V, Y)))


def picture(c, D, inside):
    F = foot(A, B, C)
    assert np.isclose(dist(B, D) / dist(D, C), dist(A, B) * s(B, A, D) / (dist(A, C) * s(D, A, C)))
    if inside:
        assert np.isclose(angle(B, A, D) + angle(D, A, C), angle(B, A, C))
    else:
        assert np.isclose(angle(B, A, D), angle(B, A, C) + angle(C, A, D))
    c.polygon([A, B, C], color="ink", width=1.0)
    if not inside:
        c.segment(C, D, color="ink", width=1.0)
        c.segment(A, D, color="accent", width=0.9)
    else:
        c.segment(A, D, color="accent", width=0.9)
    c.segment(A, F, color="muted", width=0.6, dash="dashed")
    right_mark(c, F, A, C)
    c.label((A + F) / 2, "h", pos=180, color="muted")
    angle_mark(c, A, B, D, r=12)
    angle_mark(c, A, D, C, n=2, r=18 if inside else 22)
    c.point(A, "A", pos=90)
    c.point(B, "B", pos=210)
    c.point(C, "C", pos=-90 if not inside else -30)
    c.point(D, "D", pos=-90 if inside else -30)


ALT = ("Two panels, each a triangle ABC with the base BC at the bottom and a dashed altitude of length h from A to the "
       "line BC. In (a) the point D is on the side BC, and the coloured segment AD cuts the angle at A into the angles "
       "BAD and DAC. In (b) the side BC is continued beyond C to a point D, the coloured segment AD lies outside the "
       "triangle, and the marked angles are BAD and the small angle CAD.")


@figure("g24-lgt-ratio", size=(4.6, 1.8), panels=2, alt=ALT)
def ratio(a, b):
    picture(a, pt(1.3, 0.0), True)
    a.caption = "$D$ inside $BC$"
    picture(b, pt(2.7, 0.0), False)
    b.caption = "$D$ beyond $C$"
