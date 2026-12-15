"""S6, Chapter 9, fig:pcent-three-names. A number line from 0 to 1 with a tick at each tenth and at the quarters. Above
the line, fractions at 0, 1/4, 1/2, 3/4 and 1. Under the line, two rows: the decimals 0, 0.25, 0.5, 0.75, 1 and the
percents 0 %, 25 %, 50 %, 75 %, 100 %.

Method: each label comes from one Fraction q: a \\dfrac above, dec(q) in the first row under, and q * 100 with the sign %
in the second row; the assert checks that q * 100 is a whole number.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, fr, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

U = 8.0
QS = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]
assert all((q * 100).denominator == 1 for q in QS)


@figure("s6-pcent-three-names", size=(WIDE, 1.8), alt="A number line from 0 to 1. At 0, one quarter, one half, three quarters and 1 it shows the fraction above, and the decimal and the percent below.")
def three_names(c):
    kid(c)
    c.path([(-0.15, 0), (U + 0.4, 0)], color="ink", width=0.7, arrow="->")
    for k in range(11):
        c.segment((U * k / 10, -0.11), (U * k / 10, 0.11), color="ink", width=0.5)
    for q in QS:
        x = U * float(q)
        c.segment((x, -0.18), (x, 0.18), color="ink", width=0.9)
        above = "\\dfrac{%d}{%d}" % (q.numerator, q.denominator) if q not in (0, 1) else str(int(q))
        c.label((x, 0.25), above, pos="above", gap=1.0)
        c.label((x, -0.25), dec(q), pos="below", gap=1.0, size="normalsize")
        c.label((x, -0.85), str(int(q * 100)) + "\\,\\%", pos="below", gap=1.0, color="accent", size="normalsize")
    c.text((U + 0.5, -0.45), "decimal", pos="right", size="small")
    c.text((U + 0.5, -1.05), "percent", pos="right", size="small", color="accent")
