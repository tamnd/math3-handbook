"""G25, Chapter 4, fig:fprj-frame. The standard frame of P^2(D) and the three lines through the unit point.

A vector with the coordinates (c1, c2, c3) is drawn at the weighted mean of the corners with the weights ci.wi. The
program checks that [e_1], U and [e_2 + e_3] are on one line, and in the same way for the other two corners.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

E = [(F(0), F(3)), (F(-5, 2), F(0)), (F(5, 2), F(0))]
W = (F(1), F(6, 5), F(4, 5))


def pt(*c):
    s = sum(c[i] * W[i] for i in range(3))
    return tuple(sum(c[i] * W[i] * E[i][k] for i in range(3)) / s for k in range(2))


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


U = pt(1, 1, 1)
FEET = [pt(0, 1, 1), pt(1, 0, 1), pt(1, 1, 0)]
assert all(det(E[i], U, FEET[i]) == 0 for i in range(3))


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("A triangle with the corners [e_1] at the top, [e_2] at the left and [e_3] at the right, and a coloured point U "
       "inside. Three lines go from the corners through U to the points [e_2 + e_3], [e_1 + e_3] and [e_1 + e_2] of "
       "the opposite sides.")


@figure("g25-fprj-frame", size=(FULL * 0.6, 2.7), alt=ALT)
def plot(a):
    a.polygon([f(p) for p in E], width=1.0)
    for i in range(3):
        a.segment(f(E[i]), f(FEET[i]), color="muted", width=0.8)
    a.point(f(E[0]), "[e_1]", pos="above", r=2.4, color="accent")
    a.point(f(E[1]), "[e_2]", pos="below left", r=2.4, color="accent")
    a.point(f(E[2]), "[e_3]", pos="below right", r=2.4, color="accent")
    a.point(f(U), "U", pos=52, r=2.4, gap=6.0, color="accent")
    a.point(f(FEET[0]), "[e_2 + e_3]", pos="below", r=1.9)
    a.point(f(FEET[1]), "[e_1 + e_3]", pos="right", r=1.9)
    a.point(f(FEET[2]), "[e_1 + e_2]", pos="left", r=1.9)
