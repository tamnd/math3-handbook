"""N1, Chapter 10, fig:ri-integral-additivity. The integral over [a, b] is the integral over [a, c] plus that over [c, b].

The function f(x) = 0.6 + 1.4 x - 0.75 x^2 + 0.12 x^3 of fig:ri-area-problem on [a, b] = [0.4, 3.6], cut at c = 1.9.
The two regions have the areas 2.0064 and 2.2636, and together they make the area 4.2701 of the whole region. The
program checks the sum with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style

A, C, B = 0.4, 1.9, 3.6


def f(x):
    return 0.6 + 1.4 * x - 0.75 * x * x + 0.12 * x ** 3


def prim(x):
    return Fr(3, 5) * x + Fr(7, 10) * x ** 2 - Fr(1, 4) * x ** 3 + Fr(3, 100) * x ** 4


a, c, b = Fr(2, 5), Fr(19, 10), Fr(18, 5)
I1, I2 = prim(c) - prim(a), prim(b) - prim(c)
assert I1 + I2 == prim(b) - prim(a) == Fr(13344, 3125)
assert abs(float(I1) - 2.0064) < 1e-3 and abs(float(I2) - 2.2636) < 1e-3


@figure("n1-integral-additivity", size=(WIDE, 2.0), aspect="auto", alt="The region under a wavy curve from a to b is cut by a vertical line at c into a left part and a right part in two shades.")
def additivity(cv):
    cv.axes(0, 3.9, 0, 2.3, xlabel="x", ylabel="y", xticks=[A, C, B], xticklabels=[r"$a$", r"$c$", r"$b$"], yticks=[1, 2])
    left = [A + (C - A) * i / 100 for i in range(101)]
    right = [C + (B - C) * i / 100 for i in range(101)]
    cv.region([(A, 0)] + [(x, f(x)) for x in left] + [(C, 0)], k=0.7)
    cv.region([(C, 0)] + [(x, f(x)) for x in right] + [(B, 0)], color="grey", k=0.7)
    cv.segment((C, 0), (C, f(C)), color="ink", width=style.CONSTR)
    cv.function(f, 0.2, 3.75)
    cv.label((1.15, 0.6), r"\int_a^c f", pos="center", size="footnotesize")
    cv.label((2.75, 0.6), r"\int_c^b f", pos="center", size="footnotesize")
