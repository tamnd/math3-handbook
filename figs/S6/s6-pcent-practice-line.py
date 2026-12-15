"""S6, Chapter 9, fig:pcent-practice-line. A number line from 0 % to 200 % with a tick at each 10 %; only 0 %, 100 %
and 200 % are written. Points: A at 30 %, B at 75 % (between two ticks), C at 120 % and D at 190 %.

Method: the ticks are the multiples of 10 up to 200; the points are percents placed at p / 100 of the unit.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

U = 4.0
PTS = {"A": 30, "B": 75, "C": 120, "D": 190}


@figure("s6-pcent-practice-line", size=(WIDE, 1.2), alt="A number line from 0 to 200 percent with a tick at each 10 percent. Points A, B, C and D sit on it.")
def practice_line(c):
    kid(c)
    c.path([(-0.15, 0), (2 * U + 0.4, 0)], color="ink", width=0.7, arrow="->")
    for p in range(0, 201, 10):
        big = p % 100 == 0
        c.segment((U * p / 100, -0.17 if big else -0.1), (U * p / 100, 0.17 if big else 0.1), color="ink",
                  width=0.8 if big else 0.5)
        if big:
            c.label((U * p / 100, -0.22), str(p) + "\\,\\%", pos="below", gap=1.0)
    for k, p in PTS.items():
        dot(c, U * p / 100, 0.0, label="\\text{" + k + "}")
