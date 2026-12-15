"""S6, Chapter 3, fig:rnd-to-places. Two number lines. (a) From 2.9 to 3.0 in hundredths, with a dashed line at the
middle, 2.95. A dot at 2.97 has an arrow on to 3.0: to one place, 2.97 rounds to 3.0. (b) From 0.34 to 0.35 in
thousandths, with a dashed line at 0.345. A dot at 0.348 has an arrow on to 0.35: to two places, 0.348 rounds to
0.35.

Method: dnumline() over a piece of length 1/10 and 1/100, both 9 units long, with labels only at the two ends (the
right end of (a) written with one place, 3.0). The program rounds each number with Fractions to the nearer end and
checks the result.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, hop, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CASES = [(F(29, 10), F(1, 100), F(297, 100), 1), (F(34, 100), F(1, 1000), F(348, 1000), 2)]
L = 9.0


def round_to(v, k):
    s = 10 ** k
    q = v * s
    down = F(int(q))
    return (down + (1 if q - down >= F(1, 2) else 0)) / s


assert [round_to(v, k) for _, _, v, k in CASES] == [F(3), F(35, 100)]


@figure("s6-rnd-to-places", size=(WIDE, 2.8), alt="Two number lines. The first goes from 2.9 to 3.0 in hundredths, and an arrow takes 2.97 on to 3.0. The second goes from 0.34 to 0.35 in thousandths, and an arrow takes 0.348 on to 0.35.")
def to_places(c):
    kid(c)
    for i, (lo, st, v, k) in enumerate(CASES):
        y = -2.0 * i
        hi = lo + 10 * st
        X = dnumline(c, lo, hi, st, y=y, unit=L / float(10 * st), label_every=100, major=10 * st,
                     size="normalsize", over=0.3)
        c.label((X(hi), y - 0.2), dec(hi, k), pos="below", size="normalsize", gap=1.0)
        m = lo + 5 * st
        c.segment((X(m), y - 0.05), (X(m), y + 1.0), dash="dashed", width=0.6)
        dot(c, X(v), y)
        c.label((X(v), y - 0.2), dec(v), pos="below", size="normalsize", color="accent", gap=1.0)
        r = round_to(v, k)
        assert r == hi
        hop(c, X(v), X(r) - 0.08, y=y + 0.15, height=0.45)
        c.text((-0.6, y), f"({'ab'[i]})", pos="left", size="normalsize")
