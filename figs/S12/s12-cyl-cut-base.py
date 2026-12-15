"""S12, Chapter 11, fig:cyl-cut-base. (a) A triangle ABC with the height CD on the side AB. The height cuts it into
two right triangles, and each one is half of a rectangle (dashed). (b) A pentagon cut into three triangles by the
diagonals from one corner.

Method: plain plane geometry. D is the foot of the perpendicular from C to AB. The code checks that the two right
triangles together have the area of ABC, and that the three triangles of the pentagon have the area of the pentagon.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import FRONT, SIDE, TOP, area2  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C = (0.0, 0.0), (4.0, 0.0), (1.4, 2.2)
Dp = (C[0], 0.0)
assert abs(area2([A, Dp, C]) + area2([Dp, B, C]) - area2([A, B, C])) < 1e-12
assert abs(area2([A, B, C]) - 4.0 * 2.2 / 2) < 1e-12
PENT = [(0.0, 0.0), (3.0, 0.0), (3.4, 1.8), (1.4, 2.9), (-0.4, 1.7)]
TRIS = [[PENT[0], PENT[1], PENT[2]], [PENT[0], PENT[2], PENT[3]], [PENT[0], PENT[3], PENT[4]]]
assert abs(sum(area2(t) for t in TRIS) - area2(PENT)) < 1e-12


@figure("s12-cyl-cut-base", size=(WIDE, 1.7), panels=2, alt="Two panels. In the first, a triangle ABC with the height from C down to the point D on AB. Dashed rectangles show that each of the two right triangles is half of a rectangle. In the second, a pentagon is cut into three triangles by two diagonals from one corner.")
def cut_base(a, b):
    a.polygon([A, Dp, C], fill=FRONT)
    a.polygon([Dp, B, C], fill=SIDE)
    a.polygon([A, Dp, C, (A[0], C[1])], color="muted", width=0.5, dash="dashed")
    a.polygon([Dp, B, (B[0], C[1]), C], color="muted", width=0.5, dash="dashed")
    a.right_angle(Dp, B, C)
    a.points([A, B, C, Dp], ["A", "B", "C", "D"], pos=["below left", "below right", "above", "below"])
    a.caption = "a triangle"
    for t, f in zip(TRIS, (FRONT, SIDE, TOP)):
        b.polygon(t, fill=f)
    b.caption = "a pentagon"
