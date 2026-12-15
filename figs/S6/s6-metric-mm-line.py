"""S6, Chapter 8, fig:metric-mm-line. The part of a ruler from 4 cm to 5 cm as a number line. Under each tick is the
length in centimetres (4, 4.1, ..., 5); over each tick is the same length in millimetres (40, 41, ..., 50). A dot sits
at 4.6 cm, which is 46 mm.

Method: dnumline() draws the line from 4 to 5 in steps of 0.1; the millimetre labels are 10 times the centimetre values,
computed as Fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

AT = F(46, 10)


@figure("s6-metric-mm-line", size=(WIDE, 1.3), alt="A number line from 4 to 5 centimetres in tenths, with the millimetres 40 to 50 over the ticks and a dot at 4.6 centimetres.")
def mm_line(c):
    kid(c)
    X = dnumline(c, 4, 5, "0.1", unit=9.0, size="normalsize", small="normalsize")
    for k in range(11):
        v = 4 + F(k, 10)
        c.label((X(v), 0.2), str(int(v * 10)), pos="above", size="small", color="muted", gap=1.0)
    c.text((X(5) + 0.55, -0.45), "cm", pos="right", size="normalsize")
    c.text((X(5) + 0.55, 0.45), "mm", pos="right", size="normalsize", color="muted")
    dot(c, X(AT), 0.0)
