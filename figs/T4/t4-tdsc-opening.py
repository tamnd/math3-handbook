"""T4, Chapter 5, fig:tdsc-opening.

The real points of y^2 = x^3 - 36x, the curve of the congruent number 6. It has an oval over [-6, 0] and a branch
over [6, oo). The three points of order 2 are (-6, 0), (0, 0) and (6, 0). The point P = (-3, 9) comes from the
triangle with sides 3, 4 and 5, and 2P = (25/4, -35/8) lies on the branch.

The method: the program doubles P with exact fractions by the tangent formula, checks that P and 2P lie on the curve,
and samples the two real components with points packed near the ends.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N2 = 36


def on(p):
    x, y = p
    return y * y == x ** 3 - N2 * x


def double(p):
    x, y = p
    lam = (3 * x * x - N2) / (2 * y)
    x3 = lam * lam - 2 * x
    return (x3, lam * (x - x3) - y)


P = (Fr(-3), Fr(9))
P2 = double(P)
assert on(P) and on(P2) and P2 == (Fr(25, 4), Fr(-35, 8))
assert (3 * 4) // 2 == 6 and 3 ** 2 + 4 ** 2 == 5 ** 2


def oval(a, b, n=200):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - N2 * x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


def branch(a, b, n=200):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - N2 * x, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("The curve y^2 = x^3 - 36x: a closed oval between x = -6 and x = 0, and a branch that opens to the right "
       "from x = 6. Three dots on the x-axis at -6, 0 and 6. A dot P at (-3, 9) on the top of the oval, and a dot "
       "2P at (25/4, -35/8) on the lower half of the branch.")


@figure("t4-tdsc-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.view(-8.5, 11.5, -17.5, 17.5)
    c.axes(-8.0, 10.8, -16.0, 16.0, xticks=(), yticks=(-9, 9), zero="", over=0.4)
    c.curve(oval(-6.0, 0.0))
    c.curve(branch(6.0, 10.2))
    for x, w in [(-6, "below left"), (0, "below right"), (6, "below left")]:
        c.point((x, 0), rf"({x}, 0)", pos=w)
    c.point((float(P[0]), float(P[1])), r"P = (-3, 9)", pos="above")
    c.point((float(P2[0]), float(P2[1])), r"2P = (25/4, -35/8)", pos="right")
