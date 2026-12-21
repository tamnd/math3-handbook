"""A8, Chapter 4, fig:ctab-columns. Column orthogonality in the table of S_4.

The program takes the table of S_4 in the order of the book, checks the row relation
sum_C |C| chi(g_C) psi(g_C) = 24 delta and the column relation sum_chi chi(g) chi(h) = |C_G(g)| delta, with the
centralizer orders 24, 4, 8, 3, 4 = 24/|C|, and checks that the weighted matrix U with entries
chi(g_C) sqrt(|C|/24) satisfies U U^T = I and U^T U = I (all values are real).
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure, tint

SIZES = [1, 6, 3, 8, 6]
TABLE = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
for a in TABLE:
    for b in TABLE:
        assert sum(s * x * y for s, x, y in zip(SIZES, a, b)) == (24 if a is b else 0)
CENT = [sum(r[c] ** 2 for r in TABLE) for c in range(5)]
assert CENT == [24, 4, 8, 3, 4] == [Fraction(24, s) for s in SIZES]
for c in range(5):
    for d in range(5):
        if c != d:
            assert sum(r[c] * r[d] for r in TABLE) == 0
U = np.array([[x * math.sqrt(s / 24) for x, s in zip(r, SIZES)] for r in TABLE])
assert np.allclose(U @ U.T, np.eye(5)) and np.allclose(U.T @ U, np.eye(5))

ALT = ("The character table of S 4 with five columns. Each column is shaded. Under the table a row gives the sum of "
       "the squares down each column: 24, 4, 8, 3, 4, and a second row gives 24 divided by the class size, which is "
       "the same: 24, 4, 8, 3, 4. Two columns are joined by a bracket marked sum equals 0. At the right: the matrix "
       "U with entries chi of g C times the square root of the size of C over 24 satisfies U conjugate transpose "
       "times U equals I.")

HEAD = ["1", r"(1\,2)", r"(1\,2)(3\,4)", r"(1\,2\,3)", r"(1\,2\,3\,4)"]
NAMES = ["1", r"\operatorname{sgn}", r"\chi_2", r"\chi_3", r"\chi_3'"]


@figure("a8-ctab-columns", size=(FULL, 2.8), alt=ALT)
def columns(c):
    x0, cw, rh, top = 0.0, 1.45, 0.48, 2.0
    xs = [x0 + 1.4 + cw * (j + 0.5) for j in range(5)]
    for x, h in zip(xs, HEAD):
        c.label((x, top), h, pos="center", size="footnotesize")
    line = top - 0.3
    bottom = line - rh * 5
    c.segment((x0, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 1.4, top + 0.25), (x0 + 1.4, bottom - 1.0), color="muted", width=0.4)
    for j, x in enumerate(xs):
        c.region([(x - cw / 2 + 0.08, line - 0.05), (x + cw / 2 - 0.08, line - 0.05),
                  (x + cw / 2 - 0.08, bottom + 0.05), (x - cw / 2 + 0.08, bottom + 0.05)], color="accent",
                 k=0.9 if j % 2 else 0.8)
    for i, (name, row) in enumerate(zip(NAMES, TABLE)):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.7, y), name, pos="center", size="footnotesize")
        for x, v in zip(xs, row):
            c.label((x, y), str(v), pos="center", size="footnotesize")
    c.segment((x0, bottom), (xs[-1] + cw / 2, bottom), color="muted", width=0.4)
    c.label((x0 + 0.7, bottom - 0.32), r"\sum_\chi \chi(g)^2", pos="center", size="scriptsize")
    c.label((x0 + 0.7, bottom - 0.8), r"|G|/|C|", pos="center", size="scriptsize", color="muted")
    for x, v, s in zip(xs, CENT, SIZES):
        c.label((x, bottom - 0.32), str(v), pos="center", size="footnotesize", color="accent")
        c.label((x, bottom - 0.8), f"24/{s}", pos="center", size="scriptsize", color="muted")
    c.brace((xs[2], top + 0.3), (xs[3], top + 0.3), r"\sum_\chi \chi(g)\chi(h) = 0", size="scriptsize")
    rx = xs[-1] + cw / 2 + 0.5
    c.label((rx + 1.5, line - 0.6), r"U_{\chi C} = \chi(g_C)\sqrt{|C|/|G|}", pos="center", size="footnotesize")
    c.label((rx + 1.5, line - 1.5), r"\overline{U}^{\mathsf T} U = U\,\overline{U}^{\mathsf T} = I", pos="center",
            size="footnotesize", color="accent")
