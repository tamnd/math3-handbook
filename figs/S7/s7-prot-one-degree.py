"""S7, Chapter 2, fig:prot-one-degree. One degree is a small turn: two arms of 10 cm with an angle of 1 degree
between them are less than 2 mm apart at their far ends. A zoom shows the gap.

Method: the gap at the end is 2 x 10 x sin(0.5 degrees) cm, which the assert checks is between 1.7 and 1.8 mm; one
unit of the drawing is 1 cm before the page scales it.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

V, L = (0.0, 0.0), 10.0
GAP = 2 * L * math.sin(math.radians(0.5))       # in cm
assert 0.17 < GAP < 0.18
ZC, ZK = (11.9, 0.35), 8.0                       # the centre of the zoom circle and its scale


@figure("s7-prot-one-degree", size=(FULL, 1.4), alt="Two arms 10 cm long with an angle of one degree between them; a zoom at the far end shows a gap of less than 2 mm.")
def prot_one_degree(c):
    kid(c)
    arm(c, V, 0, L)
    arm(c, V, 1, L)
    c.point(V, r=1.5)
    c.text((-0.1, -0.35), "1°", size="normalsize")
    c.brace((L + 0.02, -0.15), (0.0, -0.15), label="10 cm", math=False, size="small")
    c.circle(polar(V, L, 0.5), 0.35, width=0.5, color="muted")
    c.segment(polar(V, L, 0.5), (ZC[0] - 1.0, ZC[1]), width=0.4, color="muted", dash="dashed")
    c.circle(ZC, 1.0, width=0.6, color="muted")
    # the two arm ends seen in the zoom
    for d in (0, 1):
        y = ZC[1] + ZK * (L * math.sin(math.radians(d)) - GAP / 2)
        c.segment((ZC[0] - 0.6, y), (ZC[0] + 0.2, y), width=1.0)
    c.text((ZC[0] + 1.15, ZC[1]), "less than 2 mm", pos="right", size="small")
