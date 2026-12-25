"""T3, Chapter 4, fig:anch-orthogonality. The six characters modulo 7 as directions, and one product of two rows.

chi_j(3^k) = e(jk/6). The program checks all 36 relations of eq:anch-orthogonality-n for this table."""

from _anch import by_powers, e
from mhb.figlib import FULL, figure

CHI = [by_powers(7, 3, e(j / 6)) for j in range(6)]
COLS = [3 ** k % 7 for k in range(6)]
assert COLS == [1, 3, 2, 6, 4, 5]
for j in range(6):
    for k in range(6):
        s = sum(x * y.conjugate() for x, y in zip(CHI[j], CHI[k]))
        assert abs(s - (6 if j == k else 0)) < 1e-12
PRODUCT = [CHI[1][n] * CHI[3][n].conjugate() for n in COLS]
assert all(abs(PRODUCT[k] - e(-k / 3)) < 1e-12 for k in range(6))
ALT = ("Left: a table of six rows and six columns of small circles with arrows. In row j the arrow turns by j sixths of a "
       "full turn from one column to the next. Right: the row chi_1, the row of the conjugates of chi_3, and under a line "
       "the row of their products. The products have three directions at angles of 120 degrees, each of them twice.")
R = 0.38


def row(c, x0, y, name, values, color):
    c.label((x0 + 0.42, y), name, pos="left", size="footnotesize", gap=0)
    for k, z in enumerate(values, 1):
        c.circle((x0 + k, y), R, color="light", width=0.5)
        c.arrow((x0 + k, y), (x0 + k + R * z.real, y + R * z.imag), color=color, width=0.9)


@figure("t3-anch-orthogonality", size=(FULL * 0.95, 2.35), alt=ALT)
def table(c):
    for x0, y0 in ((0, 0), (9.2, -1)):
        c.label((x0 + 0.42, y0 + 0.75), "n", pos="left", size="footnotesize", gap=0)
        for k, n in enumerate(COLS, 1):
            c.label((x0 + k, y0 + 0.75), str(n), pos="center", size="footnotesize", gap=0)
        c.segment((x0 - 0.4, y0 + 0.5), (x0 + 6.4, y0 + 0.5), color="ink", width=0.4)
    for j in range(6):
        row(c, 0, -j, rf"\chi_{j}", [CHI[j][n] for n in COLS], "ink")
    row(c, 9.2, -1, r"\chi_1", [CHI[1][n] for n in COLS], "ink")
    row(c, 9.2, -2, r"\bar\chi_3", [CHI[3][n].conjugate() for n in COLS], "ink")
    c.segment((8.0, -2.5), (15.6, -2.5), color="ink", width=0.4)
    row(c, 9.2, -3, r"\chi_1 \bar\chi_3", PRODUCT, "accent")
