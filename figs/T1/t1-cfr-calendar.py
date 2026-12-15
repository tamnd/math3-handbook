"""T1, Chapter 7, fig:cfr-calendar. Leap-year rules as fractions near 0.2422.

A year of 365.2422 days needs about 0.2422 leap days per year. A rule with p leap years in q years drifts by one day
in 1/|p/q - 0.2422| years. The convergents of 0.2422 = [0; 4, 7, 1, 3, 4, 1, 1, 1, 2] are 1/4, 7/29, 8/33, 31/128,
132/545, ...; the Gregorian rule 97/400 is no convergent. The program checks the expansion and the drifts.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

Y = Fraction(2422, 10000)


def expand(x):
    out = []
    while True:
        a = math.floor(x)
        out.append(a)
        if x == a:
            return out
        x = 1 / (x - a)


A = expand(Y)
assert A == [0, 4, 7, 1, 3, 4, 1, 1, 1, 2]
P, Q = [0, 1], [1, 0]
for a in A:
    P.append(a * P[-1] + P[-2])
    Q.append(a * Q[-1] + Q[-2])
CONV = [Fraction(p, q) for p, q in zip(P[2:], Q[2:])]
assert [str(f) for f in CONV[:5]] == ["0", "1/4", "7/29", "8/33", "31/128"]
RULES = [(Fraction(1, 4), "Julian"), (Fraction(7, 29), ""), (Fraction(8, 33), ""), (Fraction(31, 128), ""),
         (Fraction(97, 400), "Gregorian")]
assert Fraction(97, 400) not in CONV
YEARS = [float(1 / abs(f - Y)) for f, _ in RULES]
assert [round(y) for y in YEARS] == [128, 1218, 4459, 80000, 3333]

ALT = ("Horizontal bars on a logarithmic scale for five leap-year rules, giving the number of years until each "
       "drifts one day from a year of 365.2422 days: 1 in 4 (Julian), 128 years; 7 in 29, about 1200 years; 8 in "
       "33, about 4500 years; 31 in 128, 80000 years; 97 in 400 (Gregorian), about 3300 years. The first four "
       "are convergents of 0.2422 and are blue; the Gregorian bar is orange.")


@figure("t1-cfr-calendar", size=(FULL, 1.9), aspect="auto", alt=ALT)
def bars(c):
    n = len(RULES)
    for k in (2, 3, 4, 5):
        c.segment((k, -0.3), (k, n - 0.2), color="light", width=0.4)
        c.label((k, -0.3), f"10^{k}", pos="below", size="scriptsize")
    c.text((3.5, -1.05), "years until the calendar is one day off", pos="center", size="scriptsize")
    for i, ((f, name), y) in enumerate(zip(RULES, YEARS)):
        row = n - 1 - i
        col = "series2" if name == "Gregorian" else "series1"
        x = math.log10(y)
        c.region([(1.6, row - 0.32), (x, row - 0.32), (x, row + 0.32), (1.6, row + 0.32)], color=col, k=0.6,
                 edge=col)
        lab = rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"
        c.label((1.6, row), lab, pos="left", size="scriptsize")
        c.text((x, row), f"{round(y):,}" + (f" ({name})" if name else ""), pos="right", size="scriptsize")
    c.view(0.9, 6.0, -1.3, n - 0.2)
