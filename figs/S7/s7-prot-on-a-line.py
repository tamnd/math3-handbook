"""S7, Chapter 2, fig:prot-on-a-line. Angles on a straight line. (a) One ray from a point of a line makes two angles,
50 and 130 degrees, which make 180. (b) Two rays make three angles, 40, 75 and an unknown one, which is
180 - 40 - 75 = 65 degrees.

Method: the rays are at the directions 50, and 40 and 115, so the angles are the differences of the directions;
asserts check the sums of 180.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, deg, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

VA, VB, L = (0.0, 0.0), (6.4, 0.0), 2.4
assert 50 + 130 == 180
R1, R2 = 40, 115
assert R1 + (R2 - R1) + (180 - R2) == 180 and 180 - R2 == 65 and R2 - R1 == 75


@figure("s7-prot-on-a-line", size=(FULL, 1.7), alt="Two straight lines. In (a) one ray makes angles of 50 and 130 degrees. In (b) two rays make 40, 75 and an unknown angle.")
def prot_on_a_line(c):
    kid(c)
    c.segment(polar(VA, L, 180), polar(VA, L, 0), width=1.0)
    arm(c, VA, 50, L)
    c.point(VA, r=1.5)
    c.angle(VA, polar(VA, 1, 0), polar(VA, 1, 50), label=deg(50), r=14, color="accent")
    c.angle(VA, polar(VA, 1, 50), polar(VA, 1, 180), label=deg(130), r=18, color="accent")
    c.text((VA[0], -0.55), "(a) 50° + 130° = 180°", size="normalsize")
    c.segment(polar(VB, L, 180), polar(VB, L, 0), width=1.0)
    arm(c, VB, R1, L)
    arm(c, VB, R2, L)
    c.point(VB, r=1.5)
    c.angle(VB, polar(VB, 1, 0), polar(VB, 1, R1), label=deg(R1), r=16, color="accent")
    c.angle(VB, polar(VB, 1, R1), polar(VB, 1, R2), label=deg(R2 - R1), r=16, color="accent")
    c.angle(VB, polar(VB, 1, R2), polar(VB, 1, 180), label="?", r=16, color="accent")
    c.text((VB[0], -0.55), "(b) what is the third angle?", size="normalsize")
