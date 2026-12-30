"""A14, Chapter 5, fig:ogh-holder. The fractions m/n with 1 <= n <= 12 and 1 <= m/n <= sqrt 2, one row for each
n; the largest one in each row, m_n/n, is in color, and the line x = sqrt 2 is in color. Checked by the asserts: m_n
is computed with the integer test m^2 <= 2 n^2, the largest m_n/n is 7/5, and each drawn fraction is <= sqrt 2."""

import math
from fractions import Fraction as Q

from mhb.figlib import figure


def m_of(n):
    m = 0
    while (m + 1) ** 2 <= 2 * n * n:
        m += 1
    return m


ROWS = {n: [Q(m, n) for m in range(0, m_of(n) + 1) if Q(m, n) >= 1] for n in range(1, 13)}
assert max(Q(m_of(n), n) for n in range(1, 13)) == Q(7, 5)
assert all(q * q <= 2 for row in ROWS.values() for q in row)
X0, SX, SY = 1.0, 10.0, 0.16

ALT = ("Twelve rows of dots, one for each n from 1 to 12, along a horizontal scale from 1 to 1.45. In each row the "
       "dots are the fractions m over n between 1 and the square root of 2, and the rightmost dot is in color. A "
       "vertical line in color at the square root of 2 bounds all dots.")


@figure("a14-ogh-holder", size=(4.6, 2.4), alt=ALT)
def holder(c):
    def x(v):
        return (float(v) - X0) * SX
    c.segment((0, 0), (x(1.46), 0), color="ink", width=0.5)
    for v in (1.0, 1.1, 1.2, 1.3, 1.4):
        c.tick((x(v), 0), (0, 1), length=4)
        c.label((x(v), 0), f"{v:.1f}", pos="below", size="scriptsize", gap=3)
    r2 = x(math.sqrt(2))
    c.segment((r2, 0), (r2, 13 * SY), color="accent", width=0.6)
    c.label((r2, 13 * SY), r"\sqrt{2}", pos="above", color="accent", size="scriptsize")
    for n, row in ROWS.items():
        y = n * SY
        if n in (1, 6, 12):
            c.label((0, y), f"n = {n}", pos="left", size="scriptsize")
        for q in row:
            best = q == Q(m_of(n), n)
            c.point((x(q), y), r=1.6 if best else 1.0, color="accent" if best else "ink")
    c.label((x(Q(7, 5)), 5 * SY), r"\tfrac{7}{5}", pos="above left", color="accent", size="scriptsize")
