"""T1, Chapter 2, fig:ord-sum-phi. The twelve fractions k/12 sorted by their reduced denominators.

The fractions 1/12, 2/12, ..., 12/12 are written in lowest terms and placed in the column of their denominator d,
one of the divisors 1, 2, 3, 4, 6, 12 of 12. Column d holds the phi(d) fractions j/d with gcd(j, d) = 1, so the
column heights 1, 1, 2, 2, 2, 4 add up to 12. The program reduces the fractions and checks the counts.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure, tint

N = 12
DIVS = [d for d in range(1, N + 1) if N % d == 0]
COL = {d: [] for d in DIVS}
for k in range(1, N + 1):
    f = Fraction(k, N)
    COL[f.denominator].append(f)
assert [len(COL[d]) for d in DIVS] == [sum(1 for j in range(1, d + 1) if gcd(j, d) == 1) for d in DIVS]
assert [len(COL[d]) for d in DIVS] == [1, 1, 2, 2, 2, 4] and sum(len(v) for v in COL.values()) == N

ALT = ("Six columns headed d = 1, 2, 3, 4, 6 and 12. Column 1 holds 1/1, column 2 holds 1/2, column 3 holds 1/3 and "
       "2/3, column 4 holds 1/4 and 3/4, column 6 holds 1/6 and 5/6, and column 12 holds 1/12, 5/12, 7/12 and 11/12. "
       "Below each column is phi of d: 1, 1, 2, 2, 2, 4, which add up to 12.")


@figure("t1-ord-sum-phi", size=(FULL, 2.2), alt=ALT)
def cols(c):
    w, h = 0.9, 0.36
    for i, d in enumerate(DIVS):
        x = i * w
        c.label((x, 0.35), rf"d = {d}", pos="center", size="footnotesize")
        for j, f in enumerate(COL[d]):
            y = -j * h
            c.rounded_rect(x - 0.32, y - 0.14, x + 0.32, y + 0.14, 0.05, color="series1", width=0.5,
                           fill=tint("series1", 0.85))
            c.label((x, y), rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}", pos="center", size="footnotesize")
        c.label((x, -4 * h + 0.05), rf"\varphi({d}) = {len(COL[d])}", pos="center", size="scriptsize",
                color="series2")
    c.text((len(DIVS) * w - 0.1, -4 * h + 0.05), r"sum $= 12$", pos="right", size="footnotesize")
