"""S7, Chapter 1, fig:pla-angle-parts. The parts of an angle: the vertex B and the two arms BA and BC. The arc
shows the turn from arm BC to arm BA. We call it angle ABC, with the vertex in the middle.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arms, dot, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

B = (0.0, 0.0)
TURN = 55


@figure("s7-pla-angle-parts", size=(WIDE, 1.75), alt="An angle ABC. The vertex B is at the bottom left. One arm goes from B to C along the bottom, and the other goes from B up to A. An arc between the arms shows the turn.")
def pla_angle_parts(c):
    kid(c)
    C, A = arms(c, B, 0, TURN, r=3.2, mark=0.7, width=1.2)
    dot(c, A, "A", "above")
    dot(c, C, "C", "right")
    dot(c, B, "B", "below")
    m = polar(B, 1.8, TURN)
    c.text((m[0] - 0.55, m[1] + 0.25), "arm", pos="left", size="normalsize")
    c.text((1.8, -0.35), "arm", pos="center", size="normalsize")
    c.text((-0.5, 0.75), "vertex", pos="left", size="normalsize")
    c.arrow((-0.55, 0.6), (-0.12, 0.12), color="muted", width=0.6)
    c.text(polar(B, 1.05, TURN / 2), "turn", pos="right", size="normalsize", color="accent")
