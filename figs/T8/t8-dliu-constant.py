"""T8, Chapter 3, fig:dliu-constant. The first 30 decimals of Liouville's constant and four good fractions.

The program puts a 1 in the places k! and checks for each cut after the place N = k! that the next 1 is in the place (k+1)!,
so that the error is between 10^(-(k+1)!) and 2 * 10^(-(k+1)!).
"""

from fractions import Fraction
from math import factorial

from mhb.figlib import FULL, figure, tint

PLACES = 30
ONES = [factorial(k) for k in range(1, 6)]
DIGITS = [1 if i in ONES else 0 for i in range(1, PLACES + 1)]
assert "".join(map(str, DIGITS)) == "110001" + "0" * 17 + "1" + "0" * 6
LONG = sum(Fraction(1, 10**n) for n in ONES)
CUTS = ONES[:4]
for k, n in enumerate(CUTS):
    p = sum(10 ** (n - m) for m in ONES[: k + 1])
    err = LONG - Fraction(p, 10**n)
    assert Fraction(1, 10 ** ONES[k + 1]) <= err < Fraction(2, 10 ** ONES[k + 1])

ALT = ("A row of 30 boxes with the decimals of Liouville's constant. The digit 1 is in the places 1, 2, 6 and 24, "
       "and all other digits are 0. Below the row are four bars, one for each cut after a digit 1. A thick part "
       "shows the digits of the fraction, and a thin part shows the zeros up to the next digit 1. The thin part "
       "after the place 24 leaves the picture.")


@figure("t8-dliu-constant", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.4, PLACES + 1.3, -5.0, 1.75)
    for i, d in enumerate(DIGITS):
        c.path([(i, 0), (i + 1, 0), (i + 1, 1), (i, 1)], closed=True, color="muted", width=0.4,
               fill=tint("series1", 0.7) if d else None)
        c.label((i + 0.5, 0.5), str(d), pos="center", size="scriptsize")
        if d:
            c.label((i + 0.5, 1.02), str(i + 1), pos="above", size="scriptsize", color="muted", gap=1.5)
    c.label((-0.2, 0.5), "0.", pos="left", size="scriptsize")
    for r, n in enumerate(CUTS):
        y = -1.0 - r
        end = min(ONES[r + 1] - 1, PLACES + 0.9)
        c.label((-0.3, y), f"10^{{{n}}}" if n > 1 else "10", pos="left", size="scriptsize")
        c.segment((0, y), (n, y), color="series1", width=2.4)
        if end > n:
            c.segment((n, y), (end, y), color="series1", width=0.7)
        if ONES[r + 1] <= PLACES:
            c.segment((end, y - 0.25), (end, y + 0.25), color="series1", width=0.7)
