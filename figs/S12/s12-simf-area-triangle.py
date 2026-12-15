"""S12, Chapter 6, fig:simf-area-triangle. The area of a triangle and of its enlargement with the scale factor 2
from the corner B. The base BC and the height AH both double, so the area is multiplied by 2 x 2 = 4.

Method: B = (0, 0), C = (2, 0), A = (0.6, 1.0), and the images are 2 (X - B) + B. The code checks that the height
of the image is twice the height, that H goes to the foot H', and that the area is 4 times as large.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, area, dist, enlarge, foot  # noqa: E402

from mhb.figlib import figure  # noqa: E402

B, C, A = P(0, 0), P(2, 0), P(0.6, 1.0)
K = 2
A1, C1 = enlarge(A, B, K), enlarge(C, B, K)
H, H1 = foot(A, B, C), foot(A1, B, C1)
assert abs(H1 - enlarge(H, B, K)).max() < 1e-9
assert abs(dist(A1, H1) - K * dist(A, H)) < 1e-9
assert abs(area([B, C1, A1]) - K * K * area([B, C, A])) < 1e-9


@figure("s12-simf-area-triangle", size=(3.0, 1.9), alt="A small triangle A B C inside a larger triangle A prime B C prime with the same corner B. Each triangle has a dashed height from its top corner down to the base, A H and A prime H prime. The large triangle has twice the base and twice the height.")
def simf_area_triangle(a):
    a.polygon([B, C1, A1], fill=IMAGE, color="accent", width=LINE)
    a.polygon([B, C, A], fill=START, color="ink", width=LINE)
    a.segment(A, H, color="ink", dash="dashed")
    a.segment(A1, H1, color="accent", dash="dashed")
    a.right_angle(H, C, A, s=4)
    a.right_angle(H1, C1, A1, s=4)
    for p, s, pos in ((B, "B", "below left"), (C, "C", "below"), (A, "A", "left"), (H, "H", "below"),
                      (A1, "A'", "above"), (C1, "C'", "below right"), (H1, "H'", "below")):
        a.point(p, s, pos=pos)
