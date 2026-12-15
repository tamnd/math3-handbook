"""S7, Chapter 1, fig:pla-long-arms. Two angles drawn to one scale: angle P has long arms and a small turn (30
degrees); angle Q has short arms and a larger turn (60 degrees). The size of an angle is the turn, not the length
of the arms. One canvas, so that the two pictures keep the same scale.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arms, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P, Q = (0.0, 0.0), (4.6, 0.3)
TP, TQ = 30, 60
assert TQ > TP


@figure("s7-pla-long-arms", size=(WIDE, 1.15), alt="Two angles. Angle P has long arms and opens a little. Angle Q has short arms and opens more.")
def pla_long_arms(c):
    kid(c)
    arms(c, P, 0, TP, r=3.6, mark=0.8, width=1.2)
    c.label(P, "P", pos="left")
    arms(c, Q, 0, TQ, r=1.0, mark=0.4, width=1.2)
    c.label(Q, "Q", pos="left")
