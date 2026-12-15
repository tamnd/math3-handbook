"""S12, Chapter 6, fig:simf-cut. The theorem of the parallel cut: in the triangle ABC the line DE is parallel to
the side BC, and it cuts the sides AB and AC in the same ratio, AD / AB = AE / AC.

Method: D and E are 0.6 of the way from A to B and from A to C. The code checks that DE is parallel to BC and
that AD / AB = AE / AC = DE / BC = 0.6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import LINE, START, P, dist, parallel  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = P(1.3, 2.6), P(0, 0), P(4.0, 0)
T = 0.6
D, E = A + T * (B - A), A + T * (C - A)
assert parallel(D, E, B, C)
for r in (dist(A, D) / dist(A, B), dist(A, E) / dist(A, C), dist(D, E) / dist(B, C)):
    assert abs(r - T) < 1e-9


@figure("s12-simf-cut", size=(3.0, 1.9), alt="A triangle A B C with A at the top. A segment D E, with D on A B and E on A C, is parallel to the base B C.")
def simf_cut(a):
    a.polygon([A, B, C], fill=START, color="ink", width=LINE)
    a.segment(D, E, color="accent", width=1.2)
    for p, s, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "left"),
                      (E, "E", "right")):
        a.point(p, s, pos=pos)
    for p, q in ((D, E), (B, C)):
        m = (p + q) / 2
        a.path([m + P(-0.08, 0.07), m + P(0.02, 0), m + P(-0.08, -0.07)], color="ink", width=0.6)
