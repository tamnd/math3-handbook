"""S12, Chapter 2, fig:asum-one-perp. Two lines through P perpendicular to l would meet l at A and B and make a
triangle PAB with two right angles. The figure shows a case that cannot happen, so the second line is dashed.

Method: l is the line y = 0, P = (1, 1.6), A = (1, 0), B = (1.4, 0). The segment PA is perpendicular to l; the
segment PB is drawn with a right angle mark that is false. The code checks that the true angle at B is less than
90 degrees, as the corollary says.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import angle_at, full_line, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P, A, B = np.array((1.0, 1.6)), np.array((1.0, 0.0)), np.array((1.4, 0.0))
assert abs(angle_at(A, P, B) - 90) < 1e-9 and angle_at(B, P, A) < 90


@figure("s12-asum-one-perp", size=(WIDE, 1.7), alt="A line l and a point P above it. A solid segment from P meets l at A at a right angle. A dashed segment from P meets l at B, also marked with a right angle. The triangle PAB would have two right angles.")
def asum_one_perp(c):
    kid(c)
    full_line(c, (-0.6, 0.0), 0, 0.0, 2.8, name="l", pos="right")
    c.segment(P, A, color="ink", width=1.3)
    c.segment(P, B, color="accent", width=1.3, dash="dashed")
    c.right_angle(A, P, B, s=7)
    c.right_angle(B, A, P, s=7, color="accent")
    c.point(P, "P", pos="above")
    c.point(A, "A", pos="below")
    c.point(B, "B", pos="below")
