"""A3, Chapter 5, fig:syl-heisenberg. The unitriangular 3 by 3 matrices over F_3 as the points of a box.

The matrix with entries a, b above the diagonal and c in the corner is the point (a, b, c) of a 3 by 3 by 3 box,
so there are 27 = 3^3 points, the 3-part of |GL_3(F_3)| = 26 * 24 * 18 = 11232 = 3^3 * 416. The three points with
a = b = 0 form the center. The program checks the order, the 3-part, the product rule
(a, b, c)(a', b', c') = (a + a', b + b', c + c' + a b') and the center.
"""

import itertools

from mhb.figlib import FULL, figure

F = range(3)
U = list(itertools.product(F, F, F))


def mul(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3, (x[2] + y[2] + x[0] * y[1]) % 3)


def mat(x):
    a, b, c = x
    return ((1, a, c), (0, 1, b), (0, 0, 1))


def matmul(m, n):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(3)) % 3 for j in range(3)) for i in range(3))


assert all(matmul(mat(x), mat(y)) == mat(mul(x, y)) for x in U for y in U)
GL = (27 - 1) * (27 - 3) * (27 - 9)
assert GL == 11232 and GL % 27 == 0 and (GL // 27) % 3 != 0
CENTER = [z for z in U if all(mul(z, x) == mul(x, z) for x in U)]
assert CENTER == [(0, 0, 0), (0, 0, 1), (0, 0, 2)]


def P(a, b, c):
    return (a + 0.45 * b, c + 0.32 * b)


ALT = ("A box drawn in perspective with 27 dots at the points (a, b, c), each coordinate 0, 1 or 2, with axes labelled "
       "a, b and c. The three dots on the vertical line a = b = 0 are large and coloured: they are the center of the "
       "group of unitriangular matrices with entries a, b above the diagonal and c in the top right corner.")


@figure("a3-syl-heisenberg", size=(FULL * 0.6, 2.4), alt=ALT)
def box(c):
    for a, b in itertools.product(F, F):
        c.segment(P(a, b, 0), P(a, b, 2), color="light", width=0.4)
    for a, cc in itertools.product(F, F):
        c.segment(P(a, 0, cc), P(a, 2, cc), color="light", width=0.4)
    for b, cc in itertools.product(F, F):
        c.segment(P(0, b, cc), P(2, b, cc), color="light", width=0.4)
    for x in U:
        if x in CENTER:
            c.point(P(*x), color="accent", r=2.6)
        else:
            c.point(P(*x), color="ink", r=1.5)
    c.arrow(P(0, 0, 0), P(2.7, 0, 0), color="muted")
    c.arrow(P(0, 0, 0), P(0, 2.8, 0), color="muted")
    c.arrow(P(0, 0, 0), P(0, 0, 2.7), color="muted")
    c.label(P(2.7, 0, 0), "a", pos="right", size="footnotesize")
    c.label(P(0, 2.8, 0), "b", pos="right", size="footnotesize")
    c.label(P(0, 0, 2.7), "c", pos="above", size="footnotesize")
    c.text(P(-0.15, 0, 1), "center", pos="left", size="scriptsize", color="accent")
