"""N7, Chapter 2, fig:hilb-parallelogram. The parallelogram law in the plane.

The sides are x = (2, 0) and y = (1, 3/2), and the diagonals are x + y = (3, 3/2) and x - y = (1, -3/2). The squares
of the diagonals are 45/4 and 13/4, with the sum 29/2, and twice the sum of the squares of the sides is
2 (4 + 13/4) = 29/2. The program checks the law with exact fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

X = (Fr(2), Fr(0))
Y = (Fr(1), Fr(3, 2))


def sq(v):
    return v[0] ** 2 + v[1] ** 2


S = (X[0] + Y[0], X[1] + Y[1])
D = (X[0] - Y[0], X[1] - Y[1])
assert sq(S) == Fr(45, 4) and sq(D) == Fr(13, 4) and sq(S) + sq(D) == Fr(29, 2) == 2 * (sq(X) + sq(Y))

ALT = ("A parallelogram with one corner at the origin, the side x along the horizontal axis to (2, 0), and the side y "
       "to (1, 3/2). The two diagonals are dashed: x + y from the origin to (3, 3/2), and x - y from the tip of y to "
       "the tip of x.")


def fl(v):
    return (float(v[0]), float(v[1]))


@figure("n7-hilb-parallelogram", size=(2.8, 1.6), alt=ALT)
def parallelogram(c):
    o = (0.0, 0.0)
    c.polygon([o, fl(X), fl(S), fl(Y)], color="muted", width=0.5)
    c.arrow(o, fl(X), color="ink", width=1.0)
    c.arrow(o, fl(Y), color="ink", width=1.0)
    c.segment(o, fl(S), color="accent", width=0.9, dash="dashed")
    c.segment(fl(Y), fl(X), color="accent", width=0.9, dash="dashed")
    c.point(o, r=1.4)
    c.label((1.0, 0.0), "x", pos="below", size="footnotesize")
    c.label((0.5, 0.75), "y", pos="above left", size="footnotesize")
    c.label((2.0, 1.0), "x + y", pos="above left", color="accent", size="footnotesize", gap=2)
    c.label((1.75, 0.375), "x - y", pos="right", color="accent", size="footnotesize", gap=3)
