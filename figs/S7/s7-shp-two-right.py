"""S7, Chapter 3, fig:shp-two-right. Why a triangle has at most one right or obtuse angle (Section 3). (a) Two right
angles on the base AB: the two sides go straight up, side by side, and never meet. (b) Two obtuse angles on the base
AB: the two sides lean away from each other and never meet.

Method: the sides are rays from A and B; asserts check that in (a) they are parallel and in (b) they move apart.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LINE, frame, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = (0.4, 0.3), (1.9, 0.3)
UP = 1.45
A1, B1 = polar(A, UP, 90), polar(B, UP, 90)
A2, B2 = polar(A, UP, 110), polar(B, UP, 70)
assert abs((B1[0] - A1[0]) - (B[0] - A[0])) < 1e-9          # (a): the tops are as far apart as A and B
assert B2[0] - A2[0] > B[0] - A[0]                            # (b): the tops are further apart than A and B


@figure("s7-shp-two-right", size=(FULL * 0.7, 1.45), panels=2, share=True, alt="Two attempts at a triangle. On a base AB, two sides go straight up from A and B with square marks at the bottom; they stay side by side and do not meet. On a base AB, two sides lean outward from A and B; they move apart and do not meet.")
def shp_two_right(a, b):
    for k, (pa, pb) in ((a, (A1, B1)), (b, (A2, B2))):
        kid(k, "normalsize")
        frame(k, -0.3, 0.0, 2.6, 1.85)
        k.segment(A, B, color="ink", width=LINE)
        k.path([A, pa], color="accent", width=LINE, arrow="->")
        k.path([B, pb], color="accent", width=LINE, arrow="->")
        k.label(A, "A", pos="below")
        k.label(B, "B", pos="below")
    a.right_angle(A, B, A1, s=5)
    a.right_angle(B, B1, A, s=5)
    b.angle(A, B, A2, r=9, color="accent")
    b.angle(B, B2, A, r=9, color="accent")
    a.caption = "two right angles"
    b.caption = "two obtuse angles"
