"""S7, Chapter 1, fig:pla-tilted. Right angles that do not sit on a flat line: (a) an angle with arms at 20 and 110
degrees; (b) a square turned by 30 degrees, with a right angle at each corner; (c) an angle with arms at 300 and
30 degrees. Each arm pair is checked to meet at 90 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arms, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S = 1.5
SQ = [(4.3, -0.3)]
for k in range(3):
    SQ.append(polar(SQ[-1], S, 30 + 90 * k))
assert abs((SQ[1][0] - SQ[0][0]) * (SQ[3][0] - SQ[0][0]) + (SQ[1][1] - SQ[0][1]) * (SQ[3][1] - SQ[0][1])) < 1e-9


@figure("s7-pla-tilted", size=(FULL, 1.35), alt="Three pictures of right angles that are tilted: an angle whose arms lean to the right, a square turned on its side with a right angle mark at each corner, and an angle that opens to the right.")
def pla_tilted(c):
    kid(c, "normalsize")
    arms(c, (0.6, -0.2), 20, 110, r=1.5, mark=0.5, right=True)
    c.text((0.0, -0.6), "(a)", pos="center", size="normalsize")
    c.polygon(SQ, fill=None, width=0.9)
    for k in range(4):
        v, a, b = SQ[k], SQ[(k + 1) % 4], SQ[(k - 1) % 4]
        c.right_angle(v, a, b, s=6, color="accent")
    c.text((4.3, -0.6), "(b)", pos="center", size="normalsize")
    arms(c, (7.8, 0.9), -60, 30, r=1.5, mark=0.5, right=True)
    c.text((7.8, -0.6), "(c)", pos="center", size="normalsize")
