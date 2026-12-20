"""S7, Chapter 3, fig:shp-iso-fold. The fold of Section 2. (a) An isosceles triangle ABC with AB = AC, folded along
the dashed line from A to the middle M of BC: the two halves lie on each other, so the angles at B and C are equal
(one arc each) and the fold meets BC at a right angle. (b) An equilateral triangle folds three ways, so its three
angles are equal, 60 degrees each.

Method: asserts check that M is the middle of BC, that the fold is at right angles to BC, and that the angles of the
equilateral triangle are 60 degrees.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, corner, corner_arc, frame, kid, side, ticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

B, C, A = (0.2, 0.2), (2.2, 0.2), (1.2, 2.0)
M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
ISO = [B, C, A]
assert abs(math.dist(A, B) - math.dist(A, C)) < 1e-9 and abs(A[0] - M[0]) < 1e-9
assert abs(corner(ISO, 0) - corner(ISO, 1)) < 1e-9
S = 2.0
EQU = [(0.2, 0.2), (0.2 + S, 0.2), (0.2 + S / 2, 0.2 + S * math.sqrt(3) / 2)]
assert all(abs(corner(EQU, i) - 60) < 1e-9 for i in range(3))


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


@figure("s7-shp-iso-fold", size=(FULL * 0.75, 1.55), panels=2, share=True, alt="Two triangles. An isosceles triangle ABC with a dashed fold line from A down to the middle M of BC; the angles at B and C have one arc each. An equilateral triangle with three dashed fold lines, one from each corner to the middle of the opposite side, and the label 60 degrees in each corner.")
def shp_iso_fold(a, b):
    for k in (a, b):
        kid(k, "normalsize")
        frame(k, -0.1, -0.1, 2.5, 2.15)
    a.polygon(ISO, fill=LIGHT, color="ink", width=LINE)
    a.segment(A, M, color="accent", width=0.8, dash="dashed")
    a.right_angle(M, C, A, s=5)
    for i in (1, 2):
        ticks(a, *side(ISO, i))
    corner_arc(a, ISO, 0, r=0.3)
    corner_arc(a, ISO, 1, r=0.3)
    for p, name, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (M, "M", "below")):
        a.label(p, name, pos=pos)
    a.caption = "isosceles"
    b.polygon(EQU, fill=LIGHT, color="ink", width=LINE)
    for i in range(3):
        p, q = side(EQU, i)
        b.segment(EQU[(i + 2) % 3], mid(p, q), color="accent", width=0.6, dash="dashed")
        v = EQU[i]
        inward = mid(*side(EQU, (i + 1) % 3))
        d = math.dist(v, inward)
        # the label sits a little off the fold line, turned 15 degrees from it inside the corner
        ux, uy = (inward[0] - v[0]) / d, (inward[1] - v[1]) / d
        t = math.radians(15)
        wx, wy = ux * math.cos(t) - uy * math.sin(t), ux * math.sin(t) + uy * math.cos(t)
        b.label((v[0] + 0.7 * wx, v[1] + 0.7 * wy), "60^\\circ", pos="center", size="footnotesize")
    b.caption = "equilateral"
