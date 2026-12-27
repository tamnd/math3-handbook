"""N24, Chapter 2, fig:fdet-matrices. The matrices K_n with the entries k(i/n, j/n)/n of k(x, y) = min(x, y) - xy.

The shade of a square is n K_n = k(i/n, j/n), from 0 (white) to 1/4. The program computes the determinants of I - K_n
in exact fractions and checks .84955 for n = 4 and .84197 for n = 16.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib.style import tint


def k(x, y):
    return min(x, y) - x * y


def det(m):
    m, out = [r[:] for r in m], Fraction(1)
    for i in range(len(m)):
        p = next(r for r in range(i, len(m)) if m[r][i] != 0)
        if p != i:
            m[i], m[p], out = m[p], m[i], -out
        out *= m[i][i]
        for r in range(i + 1, len(m)):
            f = m[r][i] / m[i][i]
            m[r] = [a - f * b for a, b in zip(m[r], m[i])]
    return out


def matrix(n):
    x = [Fraction(i, n) for i in range(1, n + 1)]
    return [[(i == j) - k(x[i], x[j]) / n for j in range(n)] for i in range(n)]


DET = {4: "0.84955", 16: "0.84197"}
for _n, _s in DET.items():
    assert abs(det(matrix(_n)) - Fraction(_s)) <= Fraction(1, 200000)
assert max(k(Fraction(i, 16), Fraction(j, 16)) for i in range(17) for j in range(17)) == Fraction(1, 4)

ALT = ("Two squares of cells. Left: 4 by 4 cells, darkest at row 2, column 2, and white in the last row and the last "
       "column. Right: 16 by 16 cells with the same pattern in finer steps, darkest at row 8, column 8. "
       "Below the left square stands det = .84955, below the right square det = .84197.")


@figure("n24-fdet-matrices", size=(FULL * 0.86, 2.6), panels=2, alt=ALT)
def matrices(a, b):
    for c, n in ((a, 4), (b, 16)):
        h = 1 / n
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                v = float(k(Fraction(i, n), Fraction(j, n)))
                x, y = (j - 1) * h, 1 - i * h
                if v > 0:
                    c.polygon([(x, y), (x + h, y), (x + h, y + h), (x, y + h)], fill=tint("accent", 1 - 3.6 * v),
                              color="light", width=0.3)
        for i in range(1, n if n == 4 else 0):
            c.segment((0, i * h), (1, i * h), color="muted", width=0.4)
            c.segment((i * h, 0), (i * h, 1), color="muted", width=0.4)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        c.label((0.5, 1), f"n = {n}", pos="above", size="footnotesize", gap=4)
        c.label((0.5, 0), rf"\det(I - K_{{{n}}}) \approx {DET[n][1:]}", pos="below", size="footnotesize", gap=4)
