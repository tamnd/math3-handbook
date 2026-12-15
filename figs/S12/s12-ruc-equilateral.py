"""S12, Chapter 3, fig:ruc-equilateral. The first construction of Euclid: the circle about A through B and the
circle about B through A cross at C, and the triangle ABC has three equal sides.

Method: C is the upper crossing of the circles (A, AB) and (B, AB). The code checks that AC, BC and AB are equal
and that each angle of the triangle is 60 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, draw_triangle, meet  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = (0.0, 0.0), (3.0, 0.0)
R = dist(A, B)
C, D = meet(A, R, B, R)
assert abs(dist(A, C) - R) < 1e-9 and abs(dist(B, C) - R) < 1e-9
assert all(abs(angle_at(*t) - 60) < 1e-9 for t in ((A, B, C), (B, C, A), (C, A, B)))


@figure("s12-ruc-equilateral", size=(WIDE, 2.4), alt="Two circles of the same size. The first has the centre A and passes through B; the second has the centre B and passes through A. They cross at C above AB and at a second point below it. The triangle ABC is shaded, and its three sides carry the same mark.")
def equilateral(a):
    a.circle(A, R, color="accent", width=0.6)
    a.circle(B, R, color="accent", width=0.6)
    draw_triangle(a, [A, B, C])
    for p, q in ((A, B), (B, C), (C, A)):
        a.equal_marks(p, q, 1)
    a.points([A, B], ["A", "B"], pos=["below left", "below right"])
    a.point(C, "C", pos="above")
    a.point(D)
