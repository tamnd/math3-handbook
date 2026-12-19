"""T4, Chapter 2, fig:glaw-opening.

The group law on y^2 = x^3 - 2, in two panels. Left: the chord through P = (3, 5) and Q = 2P = (129/100, -383/1000)
meets the curve a third time at P * Q, and the vertical line through that point meets the curve again at
P + Q = 3P = (164323/29241, -66234835/5000211). Right: the tangent at P, of slope 27/10, meets the curve again at
P * P = (129/100, 383/1000), and its reflection in the x-axis is 2P.

The method: the program computes the points with exact fractions by the formulas of the chapter, and checks that each
lies on the curve and that the three points of each line are collinear.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

A, B = 0, -2


def g(x):
    return x ** 3 + A * x + B


def star(p, q):
    (x1, y1), (x2, y2) = p, q
    lam = (y2 - y1) / (x2 - x1) if x1 != x2 else (3 * x1 * x1 + A) / (2 * y1)
    x3 = lam * lam - x1 - x2
    return (x3, y1 + lam * (x3 - x1)), lam


P = (Fr(3), Fr(5))
PP, LT = star(P, P)
P2 = (PP[0], -PP[1])
PQ, LC = star(P, P2)
P3 = (PQ[0], -PQ[1])
assert P2 == (Fr(129, 100), Fr(-383, 1000)) and P3[0] == Fr(164323, 29241) and LT == Fr(27, 10)
for pt in (P, P2, PQ, P3):
    assert pt[1] ** 2 == g(pt[0])
assert (PQ[1] - P[1]) * (P2[0] - P[0]) == (P2[1] - P[1]) * (PQ[0] - P[0])

ROOT = 2 ** (1 / 3)


def branch(x1, n=300):
    xs = [ROOT + (x1 - ROOT) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("Two panels showing the same curve, which opens to the right from a point on the x-axis. On the left, a line "
       "through P on the upper half and Q = 2P just below the axis climbs to a third point P * Q near the top right, "
       "and a dashed vertical segment joins it to P + Q = 3P near the bottom right. On the right, the tangent line at "
       "P touches the curve and meets it again just above the axis at P * P, and a dashed vertical segment joins that "
       "point to its mirror image 2P just below the axis.")


@figure("t4-glaw-opening", size=(FULL, 2.8), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-0.4, 7.2, -16.5, 16.5)
        c.axes(0, 6.6, -15, 15, xlabel="x", ylabel="y", xticks=[4, 6], yticks=[-10, 10], over=0.3)
        c.curve(branch(6.25))
    a.line((0.9, float(P[1] + LC * (Fr(9, 10) - P[0]))), (6.0, float(P[1] + LC * (6 - P[0]))), color="ink", width=0.6)
    a.helper(f(PQ), f(P3))
    a.point(f(P), "P", pos="above left")
    a.point(f(P2), "Q", pos="above left")
    a.point(f(PQ), "P * Q", pos="above left")
    a.point(f(P3), "P + Q = 3P", pos="below left")
    a.caption = "The chord"
    b.line((0.6, float(P[1] + LT * (Fr(6, 10) - P[0]))), (5.0, float(P[1] + LT * (5 - P[0]))), color="ink", width=0.6)
    b.helper(f(PP), f(P2))
    b.point(f(P), "P", pos="above left")
    b.point(f(PP), "P * P", pos="above left")
    b.point(f(P2), "2P", pos=-115)
    b.caption = "The tangent"
