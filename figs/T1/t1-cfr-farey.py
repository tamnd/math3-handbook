"""T1, Chapter 7, fig:cfr-farey. The Farey fractions of order 8 and the convergents of 1/phi as a path.

Each fraction a/b in [0, 1] with b <= 8 in lowest terms is drawn at height b. The convergents of
x = (sqrt 5 - 1)/2 = [0; 1, 1, 1, ...] are 0/1, 1/1, 1/2, 2/3, 3/5, 5/8: ratios of Fibonacci numbers that jump from
one side of x to the other. Each pair of neighbours in the path has |p q' - p' q| = 1, which the program checks.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 8
FAREY = sorted({Fraction(a, b) for b in range(1, N + 1) for a in range(0, b + 1)})
assert len(FAREY) == 23
X = (math.sqrt(5) - 1) / 2
CONV = [Fraction(0, 1), Fraction(1, 1), Fraction(1, 2), Fraction(2, 3), Fraction(3, 5), Fraction(5, 8)]
assert all(abs(u.numerator * v.denominator - v.numerator * u.denominator) == 1 for u, v in zip(CONV, CONV[1:]))
assert all((c < X) == (k % 2 == 0) for k, c in enumerate(CONV))
# Each convergent is the fraction nearest to x among those with denominator at most its own.
for c in CONV[2:]:
    assert min((f for f in FAREY if f.denominator <= c.denominator), key=lambda f: abs(f - Fraction(X))) == c

ALT = ("Dots for the 23 fractions from 0 to 1 with denominator at most 8, each at a height equal to its "
       "denominator, with the denominator growing downward. A vertical orange line marks x = 0.618. A blue path "
       "joins 0/1, 1/1, 1/2, 2/3, 3/5 and 5/8, zigzagging across the line and closing in on it.")


@figure("t1-cfr-farey", size=(FULL, 2.4), aspect="auto", alt=ALT)
def farey(c):
    c.view(-0.1, 1.05, -N - 0.7, -0.3)
    for b in range(1, N + 1):
        c.segment((0, -b), (1, -b), color="light", width=0.4)
        c.label((-0.07, -b), str(b), pos="center", size="scriptsize", color="muted")
    c.label((-0.07, -0.3), "q", pos="center", size="scriptsize", color="muted")
    for f in FAREY:
        c.point((float(f), -f.denominator), color="muted", r=1.0)
    c.segment((X, -0.4), (X, -N - 0.4), color="series2", width=0.7)
    c.label((X, -N - 0.4), r"x = \tfrac{\sqrt 5 - 1}{2}", pos="below", size="scriptsize", color="series2", gap=1)
    c.path([(float(f), -f.denominator) for f in CONV], color="series1", width=0.8)
    for f in CONV:
        lab = str(f.numerator) if f.denominator == 1 else rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"
        pos = "above" if f.denominator == 1 else ("left" if f < X else "right")
        c.point((float(f), -f.denominator), color="series1", r=1.6, label=lab, pos=pos, size="scriptsize")
