"""S7, Chapter 2, fig:prot-around. Angles around a point. Four rays from one point make four angles: 100, 70 and 80
degrees and an unknown one. The four angles make a full turn, so the unknown angle is 360 - 100 - 70 - 80 = 110.

Method: the rays are at the directions 0, 100, 170 and 250; the angles are the differences, and asserts check them
and the sum of 360.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, deg, kid, polar  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

V, L = (0.0, 0.0), 1.7
DIRS = [0, 100, 170, 250]
ANG = [(DIRS[(k + 1) % 4] - DIRS[k]) % 360 for k in range(4)]
assert ANG == [100, 70, 80, 110] and sum(ANG) == 360


@figure("s7-prot-around", size=(HALF, 2.0), alt="Four rays from one point make angles of 100, 70 and 80 degrees and an unknown angle.")
def prot_around(c):
    kid(c)
    for d in DIRS:
        arm(c, V, d, L)
    c.point(V, r=1.5)
    for k in range(4):
        label = "?" if k == 3 else deg(ANG[k])
        c.angle(V, polar(V, 1, DIRS[k]), polar(V, 1, DIRS[(k + 1) % 4]), label=label, r=17, color="accent")
