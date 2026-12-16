"""A4, Chapter 7, fig:rcrt-units-grid. The units of Z/21 in the grid of Z/3 x Z/7.

The class of k goes in row k mod 3 and column k mod 7. A class is a unit exactly when both remainders are units, that
is, when it is off row 0 and off column 0. So the 12 units fill a block of 2 by 6 cells, and (Z/21)^x is
(Z/3)^x x (Z/7)^x. The program fills the grid, and checks that the units are the cells off row 0 and column 0.
"""

from math import gcd

from mhb.figlib import FULL, figure, tint

M, N = 3, 7
CELL = {(k % M, k % N): k for k in range(M * N)}
UNITS = {k for k in range(M * N) if gcd(k, M * N) == 1}
assert UNITS == {k for (r, s), k in CELL.items() if r and s} and len(UNITS) == 12

ALT = ("A grid of 3 rows, for the remainders 0, 1, 2 modulo 3, and 7 columns, for the remainders 0 to 6 modulo 7. "
       "Each cell holds the number from 0 to 20 with these remainders. The 12 cells off row 0 and off column 0 are "
       "shaded; they hold the units 1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19 and 20.")

S = 0.55


@figure("a4-rcrt-units-grid", size=(FULL, 1.9), alt=ALT)
def units_grid(c):
    for (r, col), k in CELL.items():
        x, y = col * S, -r * S
        shade = tint("accent", 0.55) if k in UNITS else None
        c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4, fill=shade)
        c.label((x + S / 2, y + S / 2), str(k), pos="center", size="footnotesize", gap=0)
    for col in range(N):
        c.label((col * S + S / 2, S + 0.05), str(col), pos="above", size="scriptsize", color="muted")
    for r in range(M):
        c.label((-0.08, -r * S + S / 2), str(r), pos="left", size="scriptsize", color="muted")
    c.label((N * S / 2, S + 0.36), r"k \bmod 7", pos="above", size="footnotesize")
    c.label((-0.42, -S / 2), r"k \bmod 3", pos="left", size="footnotesize")
