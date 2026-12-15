"""S12, Chapter 6, fig:simf-third-side. The third side. Through E draw the line parallel to AB. It meets BC at F,
and DBFE is a parallelogram, so DE = BF.

Method: the triangle of fig:simf-cut, and F on BC with EF parallel to AB. The code checks that DBFE has parallel
opposite sides, that DE = BF, and that BF / BC = AE / AC.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, P, dist, meet, parallel  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = P(1.3, 2.6), P(0, 0), P(4.0, 0)
T = 0.6
D, E = A + T * (B - A), A + T * (C - A)
F = meet(E, E + (B - A), B, C)
assert parallel(E, F, A, B) and parallel(D, E, B, F)
assert abs(dist(D, E) - dist(B, F)) < 1e-9
assert abs(dist(B, F) / dist(B, C) - dist(A, E) / dist(A, C)) < 1e-9


@figure("s12-simf-third-side", size=(3.0, 1.9), alt="The triangle A B C with the segment D E parallel to B C. A segment from E down to a point F on B C is parallel to A B. The four sided shape D B F E is shaded: it is a parallelogram.")
def simf_third_side(a):
    a.polygon([D, B, F, E], fill=IMAGE, color="accent", width=LINE)
    a.polygon([A, B, C], color="ink", width=LINE)
    for p, s, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "left"),
                      (E, "E", "right"), (F, "F", "below")):
        a.point(p, s, pos=pos)
