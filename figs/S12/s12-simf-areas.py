"""S12, Chapter 6, fig:simf-areas. The step of the proof by areas. (a) The triangle DBE. (b) The triangle DCE.
Both have the base DE, and both have the same height, because BC is parallel to DE. So they have the same area.

Method: the triangle of fig:simf-cut. The heights are the perpendiculars from B and from C to the line DE. The
code checks that the two heights are equal and that the two triangles have the same area.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, P, area, dist, foot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C = P(1.3, 2.6), P(0, 0), P(4.0, 0)
T = 0.6
D, E = A + T * (B - A), A + T * (C - A)
HB, HC = foot(B, D, E), foot(C, D, E)
assert abs(dist(B, HB) - dist(C, HC)) < 1e-9
assert abs(abs(area([D, B, E])) - abs(area([D, C, E]))) < 1e-9


@figure("s12-simf-areas", size=(WIDE, 1.9), panels=2, alt="Two copies of the triangle A B C with the segment D E. In the first the triangle D B E is shaded, and a dashed perpendicular goes from B up to the line D E. In the second the triangle D C E is shaded, with a dashed perpendicular from C up to the line D E. The two perpendiculars have the same length.")
def simf_areas(a, b):
    for c, X, H, Y, cap in ((a, B, HB, E, "triangle DBE"), (b, C, HC, D, "triangle DCE")):
        c.polygon([D, X, E], fill=IMAGE, color="accent", width=LINE)
        c.polygon([A, B, C], color="ink", width=LINE)
        c.segment(D + 0.5 * (D - E), E + 0.5 * (E - D), color="muted", dash="dashed", width=0.5)
        c.segment(X, H, color="ink", dash="dashed")
        c.right_angle(H, X, Y, s=4)
        for p, s, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "above left"),
                          (E, "E", "above right")):
            c.point(p, s, pos=pos)
        c.caption = cap
