"""S7, Chapter 8, fig:circum-parts. The parts of a circle. (a) The centre O and a radius OA. Three more radii go to
other points of the circle; all four are the same length. (b) A diameter BC through the centre: it is made of
two radii, OB and OC, end to end.

Method: the points are on the circle of radius 2 about O, and the asserts check that each radius is 2 and that
B, O and C are on one line with BC = 4 = 2 x 2.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)
R = 2.0
ANG = [20, 110, 200, 300]
RAD = [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in ANG]
B, C = (-R * math.cos(math.radians(25)), -R * math.sin(math.radians(25))), (R * math.cos(math.radians(25)), R * math.sin(math.radians(25)))
assert all(abs(math.dist(O, p) - R) < 1e-12 for p in RAD + [B, C])
assert abs(math.dist(B, C) - 2 * R) < 1e-12 and abs(B[0] * C[1] - B[1] * C[0]) < 1e-12


@figure("s7-circum-parts", size=(FULL, 1.9), panels=2, share=True, alt="(a) A circle with its centre O and four radii to points of the circle, one of them OA. (b) The same circle with a diameter BC through the centre, made of two equal radii.")
def circum_parts(a, b):
    for c in (a, b):
        kid(c)
        c.circle(O, R, color="accent", width=1.3, fill=LIGHT)
        c.point(O, "O", pos="below left" if c is a else "below right")
    for k, p in enumerate(RAD):
        a.segment(O, p, color="ink", width=1.0 if k == 0 else 0.5)
        a.point(p)
    a.label(RAD[0], "A", pos="right")
    a.text((0.7 * RAD[0][0], 0.7 * RAD[0][1]), "radius", pos="above left")
    a.caption = "the centre and radii"
    b.segment(B, C, color="ink", width=1.0)
    b.equal_marks(O, B, 1)
    b.equal_marks(O, C, 1)
    b.point(B, "B", pos="left")
    b.point(C, "C", pos="right")
    b.text((0.35, 0.65), "diameter", pos="above left")
    b.caption = "a diameter"
