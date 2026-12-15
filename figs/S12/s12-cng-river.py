"""S12, Chapter 5, fig:cng-river. The width of a river by the ASA test. A is on the near bank opposite the tree T.
The surveyor walks 40 m along the bank to the post M and 40 m more to C, then 35 m away from the river to D, where
M and T are in one line. The triangles MAT and MCD are congruent.

Method: one unit is 10 m. A = (0, 0), M = (4, 0), C = (8, 0), T = (0, 3.5) on the far bank y = 3.5, and
D = (8, -3.5). The code checks that T, M and D are on one line, that the angles at A and C are right angles, and
that CD = AT.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import PALE, P, angle_at, cr, dist, draw_tri, mark_angle  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, M, C = P(0, 0), P(4, 0), P(8, 0)
T, D = P(0, 3.5), P(8, -3.5)
assert abs(cr(M - T, D - T)) < 1e-9
assert abs(angle_at(A, M, T) - 90) < 1e-9 and abs(angle_at(C, M, D) - 90) < 1e-9
assert abs(dist(C, D) - dist(A, T)) < 1e-9


@figure("s12-cng-river", size=(HALF, 2.0), alt="A river between two horizontal banks. A tree T on the far bank is opposite the point A on the near bank. Along the near bank are the post M and the point C, each 40 m on. From C a segment of 35 m goes away from the river to D. The line from T through M reaches D. Right angles at A and C, equal angles at M, and strokes on AM and MC.")
def river(a):
    a.region([(-0.8, 0), (8.8, 0), (8.8, 3.5), (-0.8, 3.5)], color="accent", k=0.9)
    a.segment(P(-0.8, 0), P(8.8, 0), color="muted")
    a.segment(P(-0.8, 3.5), P(8.8, 3.5), color="muted")
    a.text((6.2, 1.75), "river", pos="center")
    draw_tri(a, [A, M, T], fill=PALE)
    draw_tri(a, [C, M, D], fill=PALE)
    a.right_angle(A, M, T)
    a.right_angle(C, D, M)
    mark_angle(a, M, A, T, n=1, r=8)
    mark_angle(a, M, C, D, n=1, r=8)
    a.equal_marks(A, M, n=1)
    a.equal_marks(M, C, n=1)
    a.text((2, 0), "40 m", pos="below")
    a.text((6, 0), "40 m", pos="above")
    a.text((8, -1.75), "35 m", pos="right")
    a.points([A, M, C, T, D], ["A", "M", "C", "T", "D"],
             pos=["below left", "below", "above right", "above left", "below right"])
