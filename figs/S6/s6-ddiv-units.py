"""S6, Chapter 6, fig:ddiv-units. A ribbon of 1.2 m cut into pieces of 0.3 m, with a scale in metres over it and a
scale in centimetres under it: the same 4 pieces are 1.2 / 0.3 and 120 / 30.

Method: the cuts are at k x 0.3 m; the cm labels are the m labels times 100, and both divisions give 4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEN, PIECE = F(6, 5), F(3, 10)
N = LEN / PIECE
assert N == 4 and (LEN * 100) / (PIECE * 100) == N
U = 5.5


@figure("s6-ddiv-units", size=(FULL, 1.6), alt="A ribbon of 1.2 metres cut into 4 pieces of 0.3 metres. A scale above it reads 0, 0.3, 0.6, 0.9 and 1.2 metres. A scale below reads 0, 30, 60, 90 and 120 centimetres.")
def units(c):
    kid(c)
    xs = strip(c, int(N), (0, 2), length=float(LEN) * U, h=0.6)
    for k, x in enumerate(xs):
        c.segment((x, 0.6), (x, 0.8), color="ink", width=0.7)
        c.label((x, 0.85), dec(k * PIECE), pos="above", size="normalsize", gap=0.6)
        c.segment((x, 0), (x, -0.2), color="ink", width=0.7)
        c.label((x, -0.25), str(int(k * PIECE * 100)), pos="below", size="normalsize", gap=0.6)
    c.text((xs[-1] + 0.3, 1.05), "m", pos="right", size="normalsize")
    c.text((xs[-1] + 0.3, -0.45), "cm", pos="right", size="normalsize")
