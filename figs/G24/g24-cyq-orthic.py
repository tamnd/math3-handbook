"""G24, Chapter 2, fig:cyq-orthic: the orthic triangle and its incentre.

(a) An acute triangle ABC with its orthic triangle DEF; the altitudes bisect the angles of DEF, and H is its incentre.
(b) A triangle with an obtuse angle at A; now A is the incentre of DEF, and H lies on the bisector at D and on the outer
bisectors at E and F. The program asserts the equal angles that the marks show, with g24kit.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, angle_mark, centroid, feet_of_altitudes, incircle, orthocentre,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


def acute(c):
    A, B, C = triangle_from_sides(6.2, 5.4, 4.6)
    H = orthocentre(A, B, C)
    D, E, F = feet_of_altitudes(A, B, C)
    I, _ = incircle(D, E, F)
    assert np.allclose(I, H)
    for V, P, Q in ((D, E, F), (E, F, D), (F, D, E)):
        assert np.isclose(angle(P, V, H), angle(H, V, Q))
    G = centroid(A, B, C)
    c.polygon([A, B, C], color="ink", width=1.1)
    for V, P in ((A, D), (B, E), (C, F)):
        c.segment(V, P, color="muted", width=0.7)
    c.polygon([D, E, F], color="accent", width=1.1)
    angle_mark(c, D, E, H, n=1, r=12)
    angle_mark(c, D, H, F, n=1, r=12)
    angle_mark(c, E, F, H, n=2, r=9)
    angle_mark(c, E, H, D, n=2, r=9)
    angle_mark(c, F, D, H, n=3, r=9)
    angle_mark(c, F, H, E, n=3, r=9)
    c.point(H, "H", pos=5)
    for P, n in ((A, "A"), (B, "B"), (C, "C")):
        point_out(c, P, n, G)
    c.point(D, "D", pos=-90)
    c.point(E, "E", pos=20)
    c.point(F, "F", pos=160)


def obtuse(c):
    A, B, C = triangle_from_sides(6.0, 3.9, 3.1)
    H = orthocentre(A, B, C)
    D, E, F = feet_of_altitudes(A, B, C)
    I, _ = incircle(D, E, F)
    assert angle(B, A, C) > 95 and np.allclose(I, A)
    for V, P, Q in ((D, E, F), (E, F, D), (F, D, E)):
        assert np.isclose(angle(P, V, A), angle(A, V, Q))
    G = centroid(A, B, C)
    c.polygon([A, B, C], color="ink", width=1.1)
    c.segment(H, D, color="muted", width=0.7)
    c.segment(B, H, color="muted", width=0.7)
    c.segment(C, H, color="muted", width=0.7)
    c.segment(A, E, color="ink", width=0.7, dash="dotted")
    c.segment(A, F, color="ink", width=0.7, dash="dotted")
    c.polygon([D, E, F], color="accent", width=1.1)
    angle_mark(c, D, E, A, n=1, r=16)
    angle_mark(c, D, A, F, n=1, r=16)
    angle_mark(c, E, F, A, n=2, r=9)
    angle_mark(c, E, A, D, n=2, r=9)
    angle_mark(c, F, D, A, n=3, r=9)
    angle_mark(c, F, A, E, n=3, r=9)
    c.point(H, "H", pos=90)
    c.point(A, "A", pos=-60, gap=5.0)
    point_out(c, B, "B", G)
    point_out(c, C, "C", G)
    c.point(D, "D", pos=-90)
    c.point(E, "E", pos=150)
    c.point(F, "F", pos=30)


ALT = ("Two panels. (a) An acute triangle ABC with grey altitudes AD, BE, CF through H and the orthic triangle DEF "
       "drawn thick. At each vertex of DEF two equal arcs show that the altitude halves the angle, so H is the "
       "centre of the circle inside DEF. (b) A triangle with an obtuse angle at A; the feet E and F lie beyond A and "
       "H is above A, outside. The orthic triangle DEF contains A, and the equal arcs at D, E and F show that AD, "
       "AE and AF halve its angles.")


@figure("g24-cyq-orthic", size=(5.2, 3.2), panels=2, alt=ALT)
def orthic(a, b):
    acute(a)
    a.caption = "acute: $H$ is the incentre"
    obtuse(b)
    b.caption = r"obtuse at $A$: $A$ is the incentre"
