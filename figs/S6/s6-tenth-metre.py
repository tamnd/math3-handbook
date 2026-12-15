"""S6, Chapter 1, fig:tenth-metre. A piece of a metre tape from 1.2 m to 1.3 m, with a tick at each centimetre. Lan's
jump ends at the fifth centimetre after 1.2 m: 1 m and 25 cm, that is 1.25 m.

Method: dnumline from 12/10 to 13/10 with step 1/100; the dot is at 125/100. 1 cm is 1/100 m, so the count of
centimetres after 1 m is (125/100 - 1) * 100 = 25.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LAN = F(125, 100)
assert (LAN - 1) * 100 == 25


@figure("s6-tenth-metre", size=(WIDE, 1.25), alt="A piece of tape from 1.2 metres to 1.3 metres with a tick at each centimetre. A dot marks 1.25 metres.")
def metre(c):
    kid(c)
    X = dnumline(c, "1.2", "1.3", "0.01", unit=70.0, label_every=1, small="small", places=2, major="0.1", over=0.3)
    dot(c, X(LAN), 0.0, label="\\text{Lan: } 1.25\\ \\text{m}", pos="above")
    c.text((X(F(13, 10)) + 0.45, 0.0), "m", pos="right")
