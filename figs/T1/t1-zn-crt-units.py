"""T1, Chapter 1, fig:zn-crt-units. Z/15Z as a 3 by 5 grid, by the Chinese remainder theorem.

The cell in the row r (r = 0, 1, 2) and the column s (s = 0, ..., 4) holds the x in 0, ..., 14 with x = r (mod 3) and
x = s (mod 5). Each x appears once, so the map x -> (x mod 3, x mod 5) is a bijection. The units modulo 15 are
shaded: they fill the rows r = 1, 2 and the columns s = 1, ..., 4, the units modulo 3 times the units modulo 5, so
there are 2 * 4 = 8 of them. The program builds the grid and checks the bijection and the units.
"""

from math import gcd

from mhb.figlib import figure, tint

M, N = 3, 5
CELL = {(x % M, x % N): x for x in range(M * N)}
assert len(CELL) == M * N
UNITS = {x for x in range(M * N) if gcd(x, M * N) == 1}
assert UNITS == {CELL[r, s] for r in range(1, M) for s in range(1, N)} and len(UNITS) == 8

ALT = ("A grid of three rows, labelled 0, 1, 2 for x mod 3, and five columns, labelled 0 to 4 for x mod 5. The cells "
       "hold 0 to 14: row 0 holds 0, 6, 12, 3, 9; row 1 holds 10, 1, 7, 13, 4; row 2 holds 5, 11, 2, 8, 14. The eight "
       "cells in rows 1 and 2 and columns 1 to 4 are shaded; they hold the units modulo 15.")


@figure("t1-zn-crt-units", size=(2.9, 1.9), alt=ALT)
def grid(c):
    s = 0.7
    for r in range(M):
        y = (M - 1 - r) * s
        c.label((-0.3, y + s / 2), str(r), pos="center", size="footnotesize")
        for k in range(N):
            x = CELL[r, k]
            fill = tint("series1", 0.45) if x in UNITS else None
            c.path([(k * s, y), ((k + 1) * s, y), ((k + 1) * s, y + s), (k * s, y + s)], closed=True,
                   color="muted", width=0.5, fill=fill)
            c.label((k * s + s / 2, y + s / 2), str(x), pos="center", size="footnotesize")
    for k in range(N):
        c.label((k * s + s / 2, M * s + 0.22), str(k), pos="center", size="footnotesize")
    c.text((-0.3, M * s + 0.6), r"$x \bmod 3$", pos="center", size="footnotesize")
    c.text((N * s / 2, M * s + 0.6), r"$x \bmod 5$", pos="center", size="footnotesize")
