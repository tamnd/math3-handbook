"""G24, Chapter 2, fig:cyq-reflect: the reflections of the orthocentre lie on the circumcircle.

An acute triangle ABC in general position with its circumcircle, the orthocentre H, its mirror images H_a, H_b, H_c in
the lines BC, CA, AB, and its mirror image H' in the midpoint M of BC. The program asserts that the four images lie on
the circumcircle and that H' is the point opposite to A, and it draws the circle BHC, which has the same radius.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (centroid, circle_through, circumcircle, dist, midpoint, orthocentre, reflect,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


A, B, C = triangle_from_sides(6.0, 5.1, 4.3)
O, R = circumcircle(A, B, C)
H = orthocentre(A, B, C)
M = midpoint(B, C)
Ha, Hb, Hc = reflect(H, B, C), reflect(H, C, A), reflect(H, A, B)
Hp = 2 * M - H
for P in (Ha, Hb, Hc, Hp):
    assert np.isclose(dist(O, P), R)
assert np.allclose(Hp, 2 * O - A)
K, rK = circle_through(B, H, C)
assert np.isclose(rK, R) and np.allclose(K, reflect(O, B, C))

ALT = ("An acute triangle ABC inside its circumcircle with centre O. The orthocentre H is joined to its three mirror "
       "images in the side lines: H_a below BC, H_b beyond CA and H_c beyond AB, and all three lie on the "
       "circumcircle. The point H' is the mirror image of H in the midpoint M of BC; it lies on the circle "
       "opposite to A, and the diameter AH' passes through O. A dashed circle through B, H and C has the same size "
       "as the circumcircle.")


@figure("g24-cyq-reflect", size=(3.6, 3.5), alt=ALT)
def picture(c):
    G = centroid(A, B, C)
    c.circle(O, R, color="ink", width=0.8)
    c.circle(K, rK, color="muted", width=0.7, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    for P in (Ha, Hb, Hc):
        c.segment(H, P, color="accent", width=0.8)
    c.segment(H, Hp, color="accent", width=0.8, dash="dashed")
    c.segment(A, Hp, color="muted", width=0.6)
    c.point(H, "H", pos=-30)
    c.point(O, "O", pos=0)
    c.point(M, "M", pos=-120)
    point_out(c, A, "A", O)
    point_out(c, B, "B", G)
    point_out(c, C, "C", G)
    point_out(c, Ha, "H_a", O)
    point_out(c, Hb, "H_b", O)
    point_out(c, Hc, "H_c", O)
    point_out(c, Hp, "H'", O)
