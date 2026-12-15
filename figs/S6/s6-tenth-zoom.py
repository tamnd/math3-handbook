"""S6, Chapter 1, fig:tenth-zoom. Above, the number line from 0 to 1 in tenths. Below, the piece from 0.3 to 0.4 is
drawn ten times larger and cut into 10 hundredths, from 0.30 to 0.40. Dashed lines join 0.3 and 0.4 on the two lines.
A dot sits at 0.35 on both lines.

Method: both lines are dnumline; the lower one runs from 3/10 to 4/10 with step 1/100 and unit 10 times the upper
unit, shifted so that both pieces start under each other at the left.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LO, HI, P = F(3, 10), F(4, 10), F(35, 100)
assert LO < P < HI
U = 7.0


@figure("s6-tenth-zoom", size=(WIDE, 2.2), alt="A number line from 0 to 1 in tenths. The piece from 0.3 to 0.4 is drawn larger below and cut into 10 hundredths. A dot marks 0.35 on both lines.")
def zoom(c):
    kid(c)
    X = dnumline(c, 0, 1, "0.1", unit=U, label_every=1, small="small", major="0.5")
    Y = -1.8
    Z = dnumline(c, LO, HI, "0.01", y=Y, unit=U * 10, x0=0.0, label_every=5, small="small", places=2, major="0.1", over=0.2)
    for v in (LO, HI):
        c.segment((X(v), -0.55), (Z(v), Y + 0.25), color="muted", width=0.5, dash="dashed")
    dot(c, X(P), 0.0)
    dot(c, Z(P), Y)
