"""S6, Chapter 6, fig:ddiv-ribbon. A ribbon of 7 m cut into 4 equal pieces over a ruler in metres: each piece is
1.75 m, and the cuts are at 1.75 m, 3.5 m and 5.25 m.

Method: the cuts are at k x 7/4 for k = 1, 2, 3; each label is dec(7/4).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import cut_strip, dec, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEN, N = 7, 4
PIECE = F(LEN, N)
assert dec(PIECE) == "1.75"
U = 1.05


@figure("s6-ddiv-ribbon", size=(FULL, 1.4), alt="A ribbon of 7 metres over a ruler from 0 to 7 metres. It is cut into 4 equal pieces of 1.75 metres.")
def ribbon(c):
    kid(c)
    cut_strip(c, [F(k, N) for k in range(1, N)], at=(0, 0.3), length=LEN * U, h=0.6,
              labels=[dec(PIECE) + r"\ \text{m}"] * N, size="normalsize")
    c.segment((0, 0), (LEN * U, 0), color="ink", width=0.7)
    for m in range(LEN + 1):
        c.segment((m * U, 0), (m * U, -0.15), color="ink", width=0.7)
        c.label((m * U, -0.2), str(m), pos="below", size="normalsize", gap=0.8)
    c.text((LEN * U + 0.2, -0.35), "m", pos="right", size="normalsize")
