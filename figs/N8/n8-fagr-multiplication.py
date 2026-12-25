"""N8, Chapter 9, fig:fagr-multiplication. Two polynomials, their transforms, and the product.

The polynomials are a = 1 + 2x + 3x^2 and b = 4 + 5x + x^2, with the product 4 + 13x + 23x^2 + 17x^3 + 3x^4. The upper
row shows the coefficients, filled up with zeros to the length 8. The lower row shows the moduli of the sums A_k, B_k
and of A_k B_k for k = 0, ..., 7. The program checks that the inverse transform of A_k B_k gives the coefficients of the
product, and that length 4 gives 7, 13, 23, 17 instead, with 4 + 3 at the first place.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def dft(a, sign=-1):
    n = len(a)
    return [sum(a[j] * cmath.exp(sign * 2j * math.pi * j * k / n) for j in range(n)) for k in range(n)]


def product(a, b, n):
    A, B = (dft(list(p) + [0] * (n - len(p))) for p in (a, b))
    C = [x * y for x, y in zip(A, B)]
    return A, B, C, [z / n for z in dft(C, 1)]


a, b = (1, 2, 3), (4, 5, 1)
A, B, C, c8 = product(a, b, 8)
assert max(abs(x - y) for x, y in zip(c8, (4, 13, 23, 17, 3, 0, 0, 0))) < 1e-12
assert max(abs(x - y) for x, y in zip(product(a, b, 4)[3], (7, 13, 23, 17))) < 1e-12
assert abs(A[0] - 6) < 1e-12 and abs(B[0] - 10) < 1e-12 and abs(C[0] - 60) < 1e-12

ALT = ("Two rows of three charts with eight stems. Upper row: the coefficients 1, 2, 3 of the first polynomial, 4, 5, 1 "
       "of the second, and 4, 13, 23, 17, 3 of the product, each filled up with zeros. Lower row: the moduli of the two "
       "transforms, largest at k = 0 with 6 and 10, and their product, which is 60 at k = 0.")


@figure("n8-fagr-multiplication", size=(FULL, 2.9), panels=6, cols=3, aspect="auto", alt=ALT)
def multiplication(*cs):
    rows = [(list(a) + [0] * 5, "a_j", 6, "j"), (list(b) + [0] * 5, "b_j", 6, "j"),
            ([4, 13, 23, 17, 3, 0, 0, 0], "c_j", 26, "j"), ([abs(z) for z in A], r"|A_k|", 11, "k"),
            ([abs(z) for z in B], r"|B_k|", 11, "k"), ([abs(z) for z in C], r"|A_k B_k|", 66, "k")]
    for (v, name, top, letter), c in zip(rows, cs):
        col = "series1" if letter == "j" else "series2"
        c.axes(0, 7.4, 0, top, xlabel=letter, ylabel="", xticks=[0, 2, 4, 6], yticks=(), over=0.0, zero="")
        for j, y in enumerate(v):
            c.segment((j, 0), (j, y), color=col, width=1.0)
            c.point((j, y), color=col, r=1.6, hollow=letter == "k")
            if letter == "j" and y:
                c.label((j, y), str(y), pos="right", size="tiny", gap=2.5)
        c.label((5.3, 0.88 * top), name, pos="center", size="footnotesize", color=col)
        if letter == "k":
            c.label((0, v[0]), str(round(v[0])), pos="right", size="tiny", gap=2.5)
