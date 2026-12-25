"""C1, Chapter 6, fig:qdr-romberg. The errors in the Romberg table for the integral of e^x over [0, 1].

Row k uses the trapezoidal rule with 2^k panels, k = 0, ..., 6, and column j is j steps of Richardson
extrapolation, R(k, j) = R(k, j-1) + (R(k, j-1) - R(k-1, j-1))/(4^j - 1). The program checks that the errors in
column j fall by a factor near 4^(j+1) per row while they are above 1e-13 (column 0: 4, column 1: 16, column 2: 64),
as the Euler-Maclaurin formula predicts, and that R(5, 4) has an error below 1e-15.
"""

import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

EX = math.e - 1


def trap(n):
    h = 1 / n
    return h * (sum(math.exp(j * h) for j in range(1, n)) + (1 + math.e) / 2)


R = []
for k in range(7):
    row = [trap(2 ** k)]
    for j in range(1, k + 1):
        row.append(row[j - 1] + (row[j - 1] - R[k - 1][j - 1]) / (4 ** j - 1))
    R.append(row)
ERR = [[abs(v - EX) for v in row] for row in R]
for j in range(3):
    for k in range(j + 1, 7):
        if ERR[k][j] > 1e-13:
            assert 0.7 < ERR[k - 1][j] / ERR[k][j] / 4 ** (j + 1) < 1.3, (k, j)
assert ERR[5][4] < 1e-15


def y(v):
    return max(math.log10(v), -16) if v > 0 else -16


ALT = ("A plot of the error against the row k of the Romberg table, k = 0 to 6, on a scale of powers of ten. Each "
       "column of the table is a line of dots starting at its own row: column 0 (black) falls slowly, and each later "
       "column falls more steeply, until columns 3 and 4 reach the rounding level near 10^-16 at rows 6 and 5.")


@figure("c1-qdr-romberg", size=(FULL, 2.2), aspect="auto", alt=ALT)
def romberg(c):
    logaxes(c, 0, 6, -16, 0, xlabel="k", xticks=list(range(7)), yticks=[-16, -12, -8, -4, 0], xlog=False,
            xticklabels=[str(k) for k in range(7)], over=0.2)
    for j in range(6):
        pts = [(k, y(ERR[k][j])) for k in range(j, 7)]
        col = "accent" if j == 1 else "ink"
        c.polyline(pts, color=col, width=style.VECTOR, dash="solid" if j % 2 == 0 else "dashed")
        for p in pts:
            c.point(p, r=1.3, color=col)
        if j == 5:
            continue
        c.label(pts[0], f"j = {j}", pos="above right" if j == 0 else "left", size="scriptsize", math=False, gap=3,
                color=col)
