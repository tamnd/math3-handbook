"""S6, Chapter 4, fig:dadd-opening. Two ribbons laid end to end over a measuring tape: a shaded ribbon of 1.45 m and a
hatched ribbon of 0.8 m. A brace over both gives the whole length, 2.25 m.

Method: the tape runs from 0 to 3 m with a long tick at each metre and a short tick at each tenth; the ribbons are
drawn from their lengths as Fractions, and the program checks 1.45 + 0.8 = 2.25 with dec().
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, dec, hatch, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = F("1.45"), F("0.8")
T = A + B
assert dec(T) == "2.25"
U = 1.25  # drawing units for 1 m


@figure("s6-dadd-opening", size=(WIDE, 1.7), alt="A shaded ribbon of 1.45 metres and a hatched ribbon of 0.8 metres laid end to end over a measuring tape from 0 to 3 metres. A brace over both has a question mark.")
def opening(c):
    kid(c)
    for i in range(31):
        big = i % 10 == 0
        c.segment((i * U / 10, 0), (i * U / 10, -(0.3 if big else 0.14)), color="ink", width=0.8 if big else 0.4)
        if big:
            c.label((i * U / 10, -0.32), str(i // 10), pos="below", size="normalsize", gap=0.5)
    c.segment((0, 0), (3 * U, 0), color="ink", width=0.8)
    c.text((3 * U + 0.15, -0.3), "m", pos="right", size="normalsize")
    xa, xt = float(A) * U, float(T) * U
    rect(c, 0, 0.1, xa, 0.5, fill=SHADE)
    rect(c, xa, 0.1, xt, 0.5, fill=LIGHT)
    hatch(c, xa, 0.1, xt, 0.5, step=0.1)
    c.label((xa / 2, 0.5), dec(A) + r"\ \text{m}", pos="above", size="normalsize")
    c.label(((xa + xt) / 2, 0.5), dec(B) + r"\ \text{m}", pos="above", size="normalsize")
    c.brace((0, 0.95), (xt, 0.95), "?")
