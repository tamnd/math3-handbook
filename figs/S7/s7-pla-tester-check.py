"""S7, Chapter 1, fig:pla-tester-check. The right angle tester on three angles. One folded edge lies on the lower
arm and the corner sits on the vertex. (a) The other arm is inside the corner of the tester: the angle is acute. (b) The other
arm runs along the other edge: a right angle. (c) The other arm is outside the tester: the angle is obtuse.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import kid, polar, tester  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 1.6
CASES = [((0.0, 0.0), 55, "acute"), ((3.4, 0.0), 90, "right"), ((7.6, 0.0), 125, "obtuse")]


@figure("s7-pla-tester-check", size=(FULL, 1.3), alt="The paper tester on three angles. On the first, the upper arm is under the tester, so the angle is acute. On the second, the upper arm runs along the edge of the tester, so it is a right angle. On the third, the upper arm is outside the tester, so the angle is obtuse.")
def pla_tester_check(c):
    kid(c, "normalsize")
    for v, turn, name in CASES:
        c.segment(v, polar(v, R, 0), width=1.2)
        tester(c, v, 1.05, 0.0)
        top = polar(v, R, turn)
        c.segment(v, top, width=1.2, color="accent" if turn != 90 else "ink")
        if turn < 90:                                    # the part of the arm under the paper, seen through it
            c.segment(v, polar(v, 1.0, turn), width=1.2, color="accent", dash="dashed")
        c.point(v, r=1.6)
        c.text((v[0] + 0.8, -0.45), name, pos="center", size="normalsize")
