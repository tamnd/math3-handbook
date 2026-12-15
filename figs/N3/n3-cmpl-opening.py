"""N3, Chapter 3, fig:cmpl-opening.

The decimal approximations of the square root of 2 as a cascade of enlargements. Row n shows the interval
[a_n, a_n + 10^(1-n)] cut into ten parts, where a_1 = 1, a_2 = 1.4, a_3 = 1.41 and a_4 = 1.414. The part that
contains the square root of 2 is shaded, and the next row enlarges it. The left ends a_n are rational numbers that
come as close together as we like, but the point they close in on is not rational.

The method: exact integer arithmetic gives a_n = floor(10^(n-1) sqrt 2) / 10^(n-1); the program checks that
a_n^2 <= 2 < (a_n + 10^(1-n))^2 and that the shaded part of row n is the interval of row n + 1.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

A = [Fraction(math.isqrt(2 * 10 ** (2 * n)), 10 ** n) for n in range(5)]
for n in range(5):
    h = Fraction(1, 10 ** n)
    assert A[n] ** 2 <= 2 < (A[n] + h) ** 2
for n in range(4):
    k = int((A[n + 1] - A[n]) * 10 ** (n + 1))
    assert 0 <= k < 10 and A[n] + Fraction(k, 10 ** (n + 1)) == A[n + 1]
TXT = ["1", "1.4", "1.41", "1.414", "1.4142"]
ALT = ("Four number lines, one below the other, each cut into ten equal parts. The top one runs from 1 to 2 and "
       "has the part from 1.4 to 1.5 shaded. Lines from the ends of the shaded part lead down to the second number "
       "line, which runs from 1.4 to 1.5 and has the part from 1.41 to 1.42 shaded. The third runs from 1.41 to "
       "1.42 with 1.414 to 1.415 shaded, and the fourth runs from 1.414 to 1.415 with 1.4142 to 1.4143 shaded.")


@figure("n3-cmpl-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    c.view(-1.6, 11.6, -4.6, -0.3)
    for n in range(4):
        y = -1 - n
        k = int((A[n + 1] - A[n]) * 10 ** (n + 1))
        c.region([(k, y - 0.12), (k + 1, y - 0.12), (k + 1, y + 0.12), (k, y + 0.12)])
        c.path([(0, y), (10, y)], color="ink", width=0.6)
        for i in range(11):
            c.tick((i, y), (0, 1), length=3.0 if i in (0, 10) else 2.0)
        c.label((0, y), TXT[n], pos="left", size="footnotesize", gap=4)
        hi = A[n] + Fraction(1, 10 ** n)
        c.label((10, y), f"{float(hi):.{n}f}" if n else "2", pos="right", size="footnotesize", gap=4)
        c.point((0, y), color="accent", r=1.5)
        if n < 3:
            c.path([(k, y - 0.12), (0, y - 1)], color="muted", width=0.4, dash="dotted")
            c.path([(k + 1, y - 0.12), (10, y - 1)], color="muted", width=0.4, dash="dotted")
