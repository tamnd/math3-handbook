"""A4, Chapter 7, fig:rcrt-coprime. The ideals 6Z and 35Z of Z and their sum.

The top line marks the multiples of 6 and the middle line the multiples of 35, from -6 to 42. The bottom line marks
their sums a + b with a in 6Z and b in 35Z; these are all integers, since 6 * 6 - 35 = 1. An arrow joins 36 on the
top line and 35 on the middle line to 1 on the bottom line. The program checks that gcd(6, 35) = 1, that 36 - 35 = 1,
and that each integer from -6 to 42 is a sum 6u + 35v with small u and v.
"""

from math import gcd

from mhb.figlib import FULL, figure

A, B = 6, 35
X0, X1 = -6, 42
assert gcd(A, B) == 1 and 6 * A - B == 1
SUMS = {A * u + B * v for u in range(-60, 61) for v in range(-12, 13)}
assert all(n in SUMS for n in range(X0, X1 + 1))

ALT = ("Three number lines from -6 to 42. The top line has dots at the multiples of 6: -6, 0, 6, ..., 42. The middle "
       "line has dots at the multiples of 35: 0 and 35. The bottom line has a dot at every integer. Dashed lines join "
       "36 on the top line and 35 on the middle line to the dot at 1 on the bottom line, since 36 - 35 = 1.")

UNIT = 0.11
ROWS = [(r"6\mathbb{Z}", 1.2, [n for n in range(X0, X1 + 1) if n % A == 0]),
        (r"35\mathbb{Z}", 0.6, [n for n in range(X0, X1 + 1) if n % B == 0]),
        (r"6\mathbb{Z} + 35\mathbb{Z}", 0.0, list(range(X0, X1 + 1)))]


@figure("a4-rcrt-coprime", size=(FULL, 1.7), alt=ALT)
def coprime(c):
    for name, y, pts in ROWS:
        c.segment((X0 * UNIT - 0.1, y), (X1 * UNIT + 0.1, y), color="muted", width=0.5)
        c.label((X0 * UNIT - 0.15, y), name, pos="left", size="footnotesize")
        for n in pts:
            hit = (y, n) in ((1.2, 36), (0.6, 35), (0.0, 1))
            c.point((n * UNIT, y), color="accent" if hit else "ink", r=1.5 if y == 0 else 1.9)
        for n in (0, 6, 35, 36) if y == 1.2 else (0, 35) if y == 0.6 else (0, 1, 42):
            if n in pts:
                c.label((n * UNIT, y), str(n), pos="below", size="scriptsize", color="muted", gap=3)
    c.segment((36 * UNIT, 1.2), (1 * UNIT, 0.0), color="accent", width=0.6, dash="dashed")
    c.segment((35 * UNIT, 0.6), (1 * UNIT, 0.0), color="accent", width=0.6, dash="dashed")
    c.label((9 * UNIT, 0.9), r"36 - 35 = 1", pos="right", size="footnotesize")
