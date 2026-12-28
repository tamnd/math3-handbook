"""G14, Chapter 4, fig:sfin-regularity. The groups H^i(I(m - i)) on diagonals, for the ideal sheaf of the rational quartic.

The program counts sums of the exponents 0, 1, 3, 4. The diagonal of m = 2 meets a nonzero group, that of m = 3 does not.
"""

from itertools import combinations_with_replacement
from math import comb

from mhb.figlib import FULL, figure

A, D, LOW, HIGH = (0, 1, 3, 4), 4, -5, 5


def h(i, m):
    rank = len({sum(c) for c in combinations_with_replacement(A, m)}) if m >= 0 else 0
    if i == 1:
        return max(D * m + 1, 0) - rank
    return max(-D * m - 1, 0) if i == 2 else (comb(-m - 1, 3) if m <= -4 else 0)


def regular(m):
    return all(h(i, m - i) == 0 for i in (1, 2, 3))


assert [m for m in range(-4, 9) if regular(m)] == list(range(3, 9))
assert h(1, 1) == 1 and h(2, 0) == 0 and h(3, -1) == 0

ALT = ("A table with the rows i = 1, 2, 3 and the columns from -5 to 5. Row 1 has one number, 1 in the column 1. Row 2 "
       "has 19, 15, 11, 7, 3 in the columns -5 to -1. Row 3 has 4 and 1 in the columns -5 and -4. A line marked m = 3 "
       "goes through the columns 2, 1, 0 of the rows 1, 2, 3 and meets no number. A dashed line marked m = 2 goes "
       "through the columns 1, 0, -1 and meets the number 1 in row 1.")


@figure("g14-sfin-regularity", size=(FULL, 2.15), alt=ALT)
def diagonals(c):
    t = 1.0
    for m, color, dash in ((2, "series2", "dashed"), (3, "series1", "solid")):
        c.segment((m - 0.45, 0.45 * t), (m - 3.55, 3.55 * t), color=color, width=1.4, dash=dash)
        for i in (1, 2, 3):
            c.point((m - i, i * t), color=color, hollow=True, r=6.0)
        c.label((m - 3.6, 3.6 * t), f"m = {m}", pos="above", color=color, size="small")
    for i in (1, 2, 3):
        c.label((LOW - 0.8, i * t), f"i = {i}", pos="left", size="small")
        for j in range(LOW, HIGH + 1):
            if h(i, j):
                c.label((j, i * t), str(h(i, j)), pos="center", size="small")
            else:
                c.point((j, i * t), color="muted", r=0.8)
    for j in range(LOW, HIGH + 1):
        c.label((j, 0.3), str(j), pos="below", size="footnotesize", color="muted")
    c.text((LOW - 0.8, 0.3), "twist", pos="below left", size="small", color="muted")
