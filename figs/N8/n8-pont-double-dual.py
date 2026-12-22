"""N8, Chapter 10, fig:pont-double-dual. The table of the values chi_k(j) = e^(2 pi i j k/8) as hands.

The program checks that the table is symmetric, that the row k = 3 is multiplicative in j and the column j = 2 in k, and
that the eight columns are different.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N, ROW, COL = 8, 3, 2


def value(k, j):
    return cmath.exp(2j * math.pi * (j * k % N) / N)


for a in range(N):
    for b in range(N):
        assert value(a, b) == value(b, a)
        assert abs(value(ROW, a + b) - value(ROW, a) * value(ROW, b)) < 1e-12
        assert abs(value(a + b, COL) - value(a, COL) * value(b, COL)) < 1e-12
assert len({tuple(j * k % N for k in range(N)) for j in range(N)}) == N

ALT = ("A table of eight rows k = 0 to 7 and eight columns j = 0 to 7. Each cell has an arrow from its centre. All "
       "arrows of the row 0 and of the column 0 point right. In the highlighted row 3 the arrow turns by 135 degrees "
       "from cell to cell. In the highlighted column 2 it turns by 90 degrees.")


@figure("n8-pont-double-dual", size=(FULL * 0.95, 3.2), aspect="equal", alt=ALT)
def table(c):
    c.region([(-0.5, -ROW - 0.5), (N - 0.5, -ROW - 0.5), (N - 0.5, -ROW + 0.5), (-0.5, -ROW + 0.5)], color="ink")
    c.region([(COL - 0.5, -N + 0.5), (COL + 0.5, -N + 0.5), (COL + 0.5, 0.5), (COL - 0.5, 0.5)], color="accent")
    for k in range(N):
        c.label((-0.5, -k), str(k), pos="left", size="footnotesize")
        c.label((k, 0.5), str(k), pos="above", size="footnotesize")
        for j in range(N):
            z = value(k, j)
            color = "accent" if j == COL else "ink"
            c.arrow((j, -k), (j + 0.4 * z.real, -k + 0.4 * z.imag), color=color, width=0.9)
            c.point((j, -k), color=color, r=0.8)
    c.label((-1.0, 0.95), r"k \backslash j", pos="center", size="footnotesize")
    c.label((N - 0.5, -ROW), r"\chi_3", pos="right")
    c.label((COL, -N + 0.5), "e_2", pos="below", color="accent")
