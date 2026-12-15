"""S12, Chapter 6, fig:simf-river. Mai's four sticks, seen from above. The triangles TAB and DCB have right angles
at A and C and equal angles at B, so they are similar, and AT / CD = AB / CB. With AB = 12 m, CB = 4 m and
CD = 5 m the river is 15 m wide.

Method: T = (0, 15), A = (0, 0), B = (12, 0), C = (16, 0), D = (16, -5). The code checks that T, B and D are on one
line and that AT / CD = AB / CB = 3.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, area, dist  # noqa: E402

from mhb.figlib import figure  # noqa: E402

T, A, B, C, D = P(0, 15), P(0, 0), P(12, 0), P(16, 0), P(16, -5)
assert abs(area([T, B, D])) < 1e-9
assert abs(dist(A, T) / dist(C, D) - 3) < 1e-9 and abs(dist(A, B) / dist(C, B) - 3) < 1e-9


@figure("s12-simf-river", size=(3.3, 3.0), alt="The river picture as two triangles. The large triangle T A B has a right angle at A, the bank side A B of 12 metres and the unknown side A T across the river. The small triangle D C B has a right angle at C, C B of 4 metres and C D of 5 metres. The angles at B are vertically opposite and marked equal.")
def simf_river(a):
    a.polygon([T, A, B], fill=START, color="ink", width=LINE)
    a.polygon([D, C, B], fill=IMAGE, color="accent", width=LINE)
    a.right_angle(A, B, T)
    a.right_angle(C, D, B)
    a.angle(B, T, A, r=10)
    a.angle(B, D, C, r=10)
    a.label((A + B) / 2, "12", pos="below")
    a.label((B + C) / 2, "4", pos="above")
    a.label((C + D) / 2, "5", pos="right")
    a.label((A + T) / 2, "x", pos="left")
    for p, s, pos in ((T, "T", "above"), (A, "A", "below left"), (B, "B", "above right"), (C, "C", "above right"),
                      (D, "D", "below")):
        a.point(p, s, pos=pos)
