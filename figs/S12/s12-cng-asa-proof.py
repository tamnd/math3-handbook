"""S12, Chapter 5, fig:cng-asa-proof. The end of the proof of the ASA test. The side AB of the moved triangle lies on
DE, and C is on the same side as F. The arm from D at the angle of A and the arm from E at the angle of B are the
arms of the angles of DEF, so they meet at F, and C must be there too.

Method: D = (0, 0), E = (4, 0), the angle at D is 50 degrees and the angle at E is 60 degrees. F is the crossing of
the two arms. The arms are drawn on past F to show that they meet only once. The code checks the angles at F.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, cross, draw_tri, mark_angle, polar  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

D, E = P(0, 0), P(4, 0)
F = cross(D, polar(D, 1, 50), E, polar(E, 1, 120))
assert abs(angle_at(D, E, F) - 50) < 1e-9 and abs(angle_at(E, D, F) - 60) < 1e-9
assert abs(angle_at(F, D, E) - 70) < 1e-9


@figure("s12-cng-asa-proof", size=(HALF, 2.0), alt="A segment DE. An arm leaves D at 50 degrees and an arm leaves E at 60 degrees. The two arms cross at one point F, and they go on past it without meeting again.")
def asa(a):
    draw_tri(a, [D, E, F])
    a.segment(F, polar(D, 4.6, 50), color="muted", dash="dashed")
    a.segment(F, polar(E, 4.2, 120), color="muted", dash="dashed")
    mark_angle(a, D, E, F, n=1, label=r"50^\circ", r=12)
    mark_angle(a, E, F, D, n=2, label=r"60^\circ", r=10)
    a.equal_marks(D, E, n=1)
    a.points([D, E, F], ["D", "E", "F"], pos=["below left", "below right", "right"])
