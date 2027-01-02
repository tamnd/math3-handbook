"""A20, Chapter 8, fig:macd-rogers. The integers 1 to 35 in rows of five. Filled: the parts k = 1, 4 mod 5 of the
product for 2 Lambda_0 + Lambda_1; hollow: the parts k = 2, 3 mod 5 of the product for 3 Lambda_0; small: k = 0
mod 5. Checked: the exponents <Lambda + rho, gamma> over the positive roots gamma = (n, n-1), (n-1, n), (n, n) of
the affine sl2 give each k = 0, 1, 4 mod 5 once for 3 Lambda_0 and each k = 0, 2, 3 mod 5 once for 2 Lambda_0 +
Lambda_1, so the quotient by the full product leaves the classes drawn; and the first ten coefficients of the two
products are those of the table in the text."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

K = 35


def exponents(a, b, kmax):
    out = []
    for n in range(1, kmax + 1):
        for (x, y) in ((n, n - 1), (n - 1, n), (n, n)):
            e = a * x + b * y
            if e <= kmax:
                out.append(e)
    return sorted(out)


assert exponents(4, 1, K) == [k for k in range(1, K + 1) if k % 5 in (0, 1, 4)]
assert exponents(3, 2, K) == [k for k in range(1, K + 1) if k % 5 in (0, 2, 3)]


def series(classes, nmax):
    c = [1] + [0] * nmax
    for k in range(1, nmax + 1):
        if k % 5 in classes:
            for j in range(k, nmax + 1):
                c[j] += c[j - k]
    return c


assert series((1, 4), 9) == [1, 1, 1, 1, 2, 2, 3, 3, 4, 5]
assert series((2, 3), 9) == [1, 0, 1, 1, 1, 1, 2, 2, 3, 3]
ROWS = K // 5


def place(k):
    """Column k mod 5 with 0 last, row from the top."""
    col = (k - 1) % 5
    row = (k - 1) // 5
    return (col, ROWS - 1 - row)


ALT = ("A grid of seven rows and five columns holding the numbers 1 to 35, five to a row. The columns of 1, 6, 11, ... "
       "and of 4, 9, 14, ... have filled points, with the label 2 Lambda_0 + Lambda_1 above them. The columns of 2, 7, "
       "12, ... and of 3, 8, 13, ... have hollow points, with the label 3 Lambda_0 above them. The last column, 5, 10, "
       "15, ..., has small light points, with the label k = 0 (modulo 5) above it. Each point carries its number.")


@figure("a20-macd-rogers", size=(FULL, 2.9), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-0.8, 4.8, -0.6, ROWS + 0.9)
    for k in range(1, K + 1):
        p = place(k)
        r = k % 5
        if r in (1, 4):
            c.point(p, r=2.6)
        elif r in (2, 3):
            c.point(p, r=2.6, hollow=True)
        else:
            c.point(p, r=1.4, color="light")
        c.label(p, str(k), pos="right", size="scriptsize", gap=4.5)
    top = ROWS - 1 + 0.75
    c.label((0, top), r"2\Lambda_0+\Lambda_1", pos="above", size="scriptsize")
    c.label((3, top), r"2\Lambda_0+\Lambda_1", pos="above", size="scriptsize")
    c.label((1, top), r"3\Lambda_0", pos="above", size="scriptsize")
    c.label((2, top), r"3\Lambda_0", pos="above", size="scriptsize")
    c.label((4, top), r"k \equiv 0", pos="above", size="scriptsize")
