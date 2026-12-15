"""S6, Chapter 9, fig:pcent-line200. A number line from 0 to 2 with a tick at each tenth. Above the long ticks are the
numbers 0, 0.5, 1, 1.5 and 2; under them the percents 0 %, 50 %, 100 %, 150 % and 200 %. A dot marks 1.3, that is
130 %.

Method: the ticks are the multiples of 1/10 up to 2; the labels at the multiples of 1/2 are dec(q) and q * 100 with %.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

U = 4.0
P = F(13, 10)


@figure("s6-pcent-line200", size=(WIDE, 1.4), alt="A number line from 0 to 2 with the decimals 0, 0.5, 1, 1.5 and 2 above and the percents 0, 50, 100, 150 and 200 percent below. A dot marks 1.3, that is 130 percent.")
def line200(c):
    kid(c)
    c.path([(-0.15, 0), (2 * U + 0.4, 0)], color="ink", width=0.7, arrow="->")
    for k in range(21):
        q = F(k, 10)
        big = (q * 2).denominator == 1
        c.segment((U * float(q), -0.17 if big else -0.1), (U * float(q), 0.17 if big else 0.1), color="ink",
                  width=0.8 if big else 0.5)
        if big:
            c.label((U * float(q), 0.22), dec(q), pos="above", gap=1.0, size="normalsize")
            c.label((U * float(q), -0.22), str(int(q * 100)) + "\\,\\%", pos="below", gap=1.0, color="accent",
                    size="normalsize")
    dot(c, U * float(P), 0.0)
