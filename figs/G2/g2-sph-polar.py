"""G2, Chapter 7, fig:sph-polar. A spherical triangle and its polar triangle.

The corners of the polar triangle are A' = (B x C) / |B x C|, B' = (C x A) / |C x A| and C' = (A x B) / |A x B|, the
poles of the sides on the side of the opposite corners. The program checks that A' is the pole of BC on the side of
A, and that the side a' of the polar triangle is pi minus the angle at A.
"""

import math

import numpy as np

from mhb.figlib import figure
from sphkit import View, slerp, sph, unit

A, B, C = sph(10, -15), sph(5, 60), sph(65, 25)
assert np.linalg.det(np.array([A, B, C])) > 0
A1, B1, C1 = unit(np.cross(B, C)), unit(np.cross(C, A)), unit(np.cross(A, B))
assert A1 @ A > 0 and B1 @ B > 0 and C1 @ C > 0
angA = math.acos(np.clip(unit(np.cross(A, B)) @ unit(np.cross(A, C)), -1, 1))
assert abs(math.acos(B1 @ C1) - (math.pi - angA)) < 1e-12
V = View(28, 25)

ALT = ("A sphere with a shaded triangle ABC and a second triangle with corners A prime, B prime and C prime drawn in "
       "outline. A prime is the pole of the great circle through B and C, on the same side as A, and in the same "
       "way for B prime and C prime.")


def side(P, Q):
    return slerp(P, Q, 50)


@figure("g2-sph-polar", size=(2.6, 2.5), alt=ALT)
def polar(c):
    V.outline(c)
    t = side(A, B) + side(B, C)[1:] + side(C, A)[1:]
    V.region(c, t)
    V.curve(c, t, color="accent", width=1.2)
    t1 = side(A1, B1) + side(B1, C1)[1:] + side(C1, A1)[1:]
    V.curve(c, t1, color="ink", width=0.9)
    V.point(c, A, "A", pos="left")
    V.point(c, B, "B", pos="right")
    V.point(c, C, "C", pos="above")
    V.point(c, A1, "A'", pos="right")
    V.point(c, B1, "B'", pos="left")
    V.point(c, C1, "C'", pos="below")
