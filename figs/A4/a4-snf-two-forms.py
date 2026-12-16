"""A4, Chapter 9, fig:snf-two-forms. One reduction in two rings.

Left: for A = [[2, 1], [0, 2]] the matrix xI - A = [[x - 2, -1], [0, x - 2]] over Q[x]. Its entries have the gcd 1
(the entry -1 is a unit) and its determinant is (x - 2)^2, so its Smith normal form is diag(1, (x - 2)^2). Right: the
integer matrix B = [[4, 6], [6, 4]] has the gcd 2 of its entries and the determinant -20, so its form is diag(2, 10).
The program checks the determinants at many values of x and the gcds.
"""

from math import gcd

from mhb.figlib import FULL, figure

B = [[4, 6], [6, 4]]
assert gcd(gcd(B[0][0], B[0][1]), gcd(B[1][0], B[1][1])) == 2
assert B[0][0] * B[1][1] - B[0][1] * B[1][0] == -20 and 2 * 10 == 20
for x in range(-5, 6):
    m = [[x - 2, -1], [0, x - 2]]
    assert m[0][0] * m[1][1] - m[0][1] * m[1][0] == (x - 2) ** 2

ALT = ("Two panels. Left: the matrix with rows x - 2, -1 and 0, x - 2, an arrow, and the diagonal matrix with 1 and "
       "(x - 2) squared; below them the module Q[x]/((x - 2)^2). Right: the matrix with rows 4, 6 and 6, 4, an arrow, "
       "and the diagonal matrix with 2 and 10; below them the group Z/2 + Z/10.")


def matrix(c, m, x0, y0, w, h=0.36, shade=()):
    for i in range(2):
        for j in range(2):
            x, y = x0 + j * w, y0 - (i + 1) * h
            if (i, j) in shade:
                c.region([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="accent")
            c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="muted", width=0.4)
            c.label((x + w / 2, y + h / 2), m[i][j], pos="center", size="footnotesize", gap=0)


@figure("a4-snf-two-forms", size=(FULL * 0.9, 1.6), alt=ALT)
def two_forms(c):
    w = 0.55
    matrix(c, [["x - 2", "-1"], ["0", "x - 2"]], 0.0, 0.0, w)
    c.label((w, 0.05), "xI - A", pos="above", size="footnotesize")
    c.arrow((2 * w + 0.08, -0.36), (2 * w + 0.48, -0.36), color="muted", width=0.6)
    matrix(c, [["1", "0"], ["0", "(x - 2)^2"]], 2 * w + 0.56, 0.0, 0.62, shade=[(0, 0), (1, 1)])
    c.label((1.45, -0.95), r"\mathbb{Q}[x]/((x - 2)^2)", pos="center", size="footnotesize")
    x0, v = 3.45, 0.4
    matrix(c, [["4", "6"], ["6", "4"]], x0, 0.0, v)
    c.label((x0 + v, 0.05), "B", pos="above", size="footnotesize")
    c.arrow((x0 + 2 * v + 0.08, -0.36), (x0 + 2 * v + 0.48, -0.36), color="muted", width=0.6)
    matrix(c, [["2", "0"], ["0", "10"]], x0 + 2 * v + 0.56, 0.0, v, shade=[(0, 0), (1, 1)])
    c.label((x0 + 2 * v + 0.28, -0.95), r"\mathbb{Z}/2 \oplus \mathbb{Z}/10", pos="center", size="footnotesize")
