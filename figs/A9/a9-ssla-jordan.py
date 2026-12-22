"""A9, Chapter 5, fig:ssla-jordan. A matrix of sl_3 as the sum of its diagonalizable part and its nilpotent part.

The program computes s = I - (x - I)^2 / 3 and n = x - s, and checks that they commute and have trace 0.
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure, tint

ONE = np.array([[Fraction(int(i == j)) for j in range(3)] for i in range(3)])
X = np.array([[Fraction(a) for a in r] for r in ([1, 1, 1], [0, 1, 0], [0, 0, -2])])
S = ONE - (X - ONE) @ (X - ONE) * Fraction(1, 3)
N = X - S
assert (S @ N == N @ S).all() and not (N @ N).any() and not ((S - ONE) @ (S + 2 * ONE)).any()
assert X.trace() == S.trace() == N.trace() == 0

ALT = ("Three 3 by 3 matrices. x has the rows (1, 1, 1), (0, 1, 0), (0, 0, -2). It equals s with the rows (1, 0, 1), "
       "(0, 1, 0), (0, 0, -2) plus n with a single 1 in the first row and second column. The nonzero entries are shaded.")


def matrix(c, k, x0, name):
    s = 0.38
    for i in range(3):
        for j in range(3):
            a, b = x0 + j * s, -(i + 1) * s
            c.polygon([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], color="muted", width=0.4,
                      fill=tint("accent", 0.7) if k[i][j] else None)
            c.label((a + s / 2, b + s / 2), str(k[i][j]), pos="center", size="footnotesize")
    c.label((x0 + 1.5 * s, -3 * s - 0.06), name, pos="below", size="footnotesize")


@figure("a9-ssla-jordan", size=(FULL, 1.6), alt=ALT)
def jordan(c):
    matrix(c, X, 0, r"x")
    c.label((1.4, -0.57), "=", pos="center")
    matrix(c, S, 1.66, r"s \text{, diagonalizable}")
    c.label((3.06, -0.57), "+", pos="center")
    matrix(c, N, 3.32, r"n \text{, nilpotent}")
