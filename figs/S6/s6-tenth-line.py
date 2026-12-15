"""S6, Chapter 1, fig:tenth-line. A number line from 0 to 2 with a tick at each tenth; every tick has its decimal
under it. Two points: 0.7 (7 tenths from 0) and 1.3 (13 tenths from 0, that is 1 and 3 tenths).

Method: dnumline with step 0.1 and a label at every tick; the points are 7/10 and 13/10.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PTS = (F(7, 10), F(13, 10))


@figure("s6-tenth-line", size=(FULL, 1.0), alt="A number line from 0 to 2 marked in tenths, from 0.1 up to 1.9, with dots at 0.7 and 1.3.")
def tenth_line(c):
    kid(c)
    X = dnumline(c, 0, 2, "0.1", unit=6.0, label_every=1, small="small")
    for p in PTS:
        dot(c, X(p), 0.0, label=dec(p), pos="above")
