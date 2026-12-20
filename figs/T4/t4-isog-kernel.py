"""T4, Chapter 9, fig:isog-kernel.

The real points of y^2 = x^3 - x and its four points of order dividing 2: O at infinity and T1 = (-1, 0),
T2 = (0, 0), T3 = (1, 0). Each Ti spans a subgroup {O, Ti} of order 2, and Velu's formulas give the quotient curve:
y^2 = x^3 - 11x + 14 for T1, y^2 = x^3 + 4x for T2, y^2 = x^3 - 11x - 14 for T3.

The method: the program applies Velu's formulas a4' = a4 - 5v, a6' = a6 - 7 e v with v = 3e^2 + a4 for each root
e, checks the three codomains, and checks their j-invariants 287496, 1728, 287496.
"""

import math
from fractions import Fraction

from mhb.figlib import figure

A4 = -1
ROOTS = [-1, 0, 1]
IMG = {}
for e in ROOTS:
    v = 3 * e * e + A4
    IMG[e] = (A4 - 5 * v, -7 * e * v)
assert IMG == {-1: (-11, 14), 0: (4, 0), 1: (-11, -14)}


def j(a, b):
    return Fraction(1728 * 4 * a ** 3, 4 * a ** 3 + 27 * b * b)


assert [j(*IMG[e]) for e in ROOTS] == [287496, 1728, 287496]


def side(a, b, n=160):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - x, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def oval():
    xs = [-1 + (1 - math.cos(math.pi * k / 120)) / 2 for k in range(121)]
    top = [(x, math.sqrt(max(x ** 3 - x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)]


ALT = ("The curve y^2 = x^3 - x with its oval and its branch. Three dots on the x-axis at -1, 0 and 1 are "
       "labelled T1, T2, T3. From each dot a line goes down to an equation: y^2 = x^3 - 11x + 14 under T1, "
       "y^2 = x^3 + 4x under T2 and y^2 = x^3 - 11x - 14 under T3. An arrow at the top marks O.")


@figure("t4-isog-kernel", size=(4.6, 2.5), aspect="auto", alt=ALT)
def kernel(c):
    c.view(-2.6, 2.6, -3.5, 2.6)
    c.axes(-1.5, 2.1, -2.0, 2.2, xticks=(), yticks=(), over=0.2, zero="")
    c.curve(oval(), closed=True)
    c.curve(side(1.0, 1.9))
    names = {-1: "T_1", 0: "T_2", 1: "T_3"}
    eqs = {-1: r"y^2 = x^3 - 11x + 14", 0: r"y^2 = x^3 + 4x", 1: r"y^2 = x^3 - 11x - 14"}
    xs = {-1: -1.75, 0: 0.0, 1: 1.75}
    for e in ROOTS:
        c.point((e, 0), names[e], pos="above right" if e == 0 else "above left", r=2.2)
        c.segment((e, -0.1), (xs[e], -2.65), color="muted", width=0.4, dash="dashed")
        c.label((xs[e], -2.95), eqs[e], pos="center", size="scriptsize")
    c.arrow((2.15, 1.6), (2.15, 2.45), width=0.5, label="O", at=1.0, pos="right")
