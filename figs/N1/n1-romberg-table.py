"""N1, Chapter 13, fig:num-romberg. The Romberg table for the integral of 1/x over [1, 2], shaded by correct digits.

Row k starts with the trapezoidal sum R(k, 0) = T_{2^k}; each further entry is
R(k, j) = R(k, j-1) + (R(k, j-1) - R(k-1, j-1))/(4^j - 1). The program computes the table in float64 for k = 0 to 5,
writes in each cell the number of correct digits -log10 |R(k, j) - ln 2|, rounded to one decimal, and shades the
cell darker for more digits. It checks that the column j = 1 is Simpson's rule S_{2^k} and the values that the text
quotes: R(5, 0) has 4.2 digits, R(5, 5) has 11.6.
"""

import math

from mhb.figlib import FULL, figure, style, tint

LN2 = math.log(2)
M = 5


def f(x):
    return 1 / x


def trap(n):
    h = 1 / n
    return h * ((f(1) + f(2)) / 2 + sum(f(1 + k * h) for k in range(1, n)))


def simp(n):
    h = 1 / n
    return h / 3 * (f(1) + f(2) + sum((4 if k % 2 else 2) * f(1 + k * h) for k in range(1, n)))


R = []
for k in range(M + 1):
    row = [trap(2 ** k)]
    for j in range(1, k + 1):
        row.append(row[j - 1] + (row[j - 1] - R[k - 1][j - 1]) / (4 ** j - 1))
    R.append(row)
assert all(abs(R[k][1] - simp(2 ** k)) < 1e-15 for k in range(1, M + 1))
D = [[-math.log10(abs(v - LN2)) for v in row] for row in R]
assert round(D[5][0], 1) == 4.2 and round(D[5][5], 1) == 11.6
assert all(D[k][j] > D[k][j - 1] for k in range(1, M + 1) for j in range(1, k + 1))

W, H = 1.0, 0.42

ALT = ("A triangle of cells in six rows. Row k has k + 1 cells. Each cell shows the number of correct digits of "
       "its entry. The first column goes from 1.2 to 4.2 digits; along each row the digits grow, and the last cell "
       "of the last row has 11.6 digits. Darker cells have more digits.")


@figure("n1-romberg-table", size=(FULL, 2.2), aspect="auto", alt=ALT)
def romberg(a):
    for k in range(M + 1):
        y = -k * H
        a.label((-0.15, y - H / 2), f"{2 ** k}", pos="left", size="footnotesize", gap=0)
        for j in range(k + 1):
            x = j * W
            d = D[k][j]
            share = max(0.0, min(1.0, d / 12))
            a.polygon([(x, y), (x + W, y), (x + W, y - H), (x, y - H)], fill=tint("accent", 0.92 - 0.5 * share),
                      color="white", width=style.VECTOR)
            a.label((x + W / 2, y - H / 2), f"{d:.1f}", pos="center", size="footnotesize",
                    gap=0)
    for j in range(M + 1):
        a.label((j * W + W / 2, 0), f"j = {j}", pos="above", size="footnotesize", gap=2)
    a.label((-0.15, 0), "n", pos="above left", size="footnotesize", gap=2)
