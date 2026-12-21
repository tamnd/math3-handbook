"""T4, Chapter 11, fig:cnum-bijection.

The two maps of the theorem on triangles and points for n = 6. On the left is the triangle with legs 3 and 4 and
hypotenuse 5. On the right is the curve y^2 = x^3 - 36x with the point (12, 36). The upper arrow sends the triangle
to the point by x = nb/(c - a), y = 2n^2/(c - a); the lower arrow sends the point back by a = (x^2 - n^2)/y,
b = 2nx/y, c = (x^2 + n^2)/y.

The method: the program applies both maps with exact fractions and checks that they are inverse on this pair. The
curve is drawn in its own coordinates, scaled into a box to the right of the triangle, with samples packed near the
points of order 2.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N = 6
a, b, c = Fr(3), Fr(4), Fr(5)
x, y = N * b / (c - a), 2 * N * N / (c - a)
assert (x, y) == (12, 36) and y * y == x ** 3 - N * N * x
assert ((x * x - N * N) / y, 2 * N * x / y, (x * x + N * N) / y) == (a, b, c)

OX, SX, SY = 10.2, 0.2, 0.055          # the curve box: X = OX + SX x, Y = SY y


def to(px, py):
    return (OX + SX * px, SY * py)


def oval(lo, hi, n=160):
    xs = [lo + (hi - lo) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(u, math.sqrt(max(u ** 3 - N * N * u, 0))) for u in xs]
    return [to(*p) for p in top + [(u, -v) for u, v in reversed(top)][1:]]


def branch(lo, hi, n=160):
    xs = [lo + (hi - lo) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(u, math.sqrt(max(u ** 3 - N * N * u, 0))) for u in xs]
    return [to(*p) for p in [(u, -v) for u, v in reversed(top)] + top[1:]]


ALT = ("On the left, a right triangle with horizontal leg 4, vertical leg 3 and hypotenuse 5. On the right, the "
       "curve y^2 = x^3 - 36x, an oval and a branch, with the point (12, 36) marked. An arrow from the triangle to "
       "the curve above is labelled x = nb/(c - a), y = 2n^2/(c - a). An arrow back below is labelled "
       "a = (x^2 - n^2)/y, b = 2nx/y, c = (x^2 + n^2)/y.")


@figure("t4-cnum-bijection", size=(FULL, 2.2), aspect="equal", alt=ALT)
def bijection(cv):
    cv.view(-0.9, 13.9, -2.6, 2.6)
    A, B, C = (0.0, -1.5), (4.0, -1.5), (0.0, 1.5)
    cv.region([A, B, C], color="accent", edge="accent")
    cv.right_angle(A, B, C)
    cv.label((2.0, -1.5), "b = 4", pos="below", size="footnotesize")
    cv.label((0.0, 0.0), "a = 3", pos="left", size="footnotesize")
    cv.label((2.0, 0.0), "c = 5", pos="above right", size="footnotesize")
    cv.segment(to(-7.5, 0), to(17.5, 0), color="muted", width=0.5)
    cv.segment(to(0, -44), to(0, 44), color="muted", width=0.5)
    cv.label(to(17.5, 0), "x", pos="right", size="footnotesize", color="muted")
    cv.label(to(0, 44), "y", pos="above", size="footnotesize", color="muted")
    cv.curve(oval(-6.0, 0.0))
    cv.curve(branch(6.0, 14.6))
    cv.point(to(12, 36), "(12, 36)", pos="left")
    cv.arrow((4.3, 1.3), (8.6, 1.3), label=r"x = \tfrac{nb}{c - a},\ y = \tfrac{2n^2}{c - a}", at=0.5,
             pos="above")
    cv.arrow((8.6, -1.3), (4.3, -1.3), label=r"a = \tfrac{x^2 - n^2}{y},\ b = \tfrac{2nx}{y},\ "
             r"c = \tfrac{x^2 + n^2}{y}", at=0.5, pos="below")
