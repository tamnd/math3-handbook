"""N1, Chapter 16, fig:elem-first-zero-cos. Partial sums of the cosine series trap its first zero.

The partial sums C_2(x) = 1 - x^2/2 and C_4(x) = 1 - x^2/2 + x^4/24 bound cos x below and above on [0, 2], so the
first zero z of cos lies between their zeros sqrt 2 = 1.41421 and 1.59245. Section 6 defines pi = 2z. The method:
the program checks C_2 <= cos <= C_4 on a grid of [0, 2], finds the three zeros by bisection, and checks them
against the numbers in the text (1.5924504340 and pi/2).
"""

import math

from mhb.figlib import WIDE, figure, style


def c2(x):
    return 1 - x * x / 2


def c4(x):
    return 1 - x * x / 2 + x ** 4 / 24


def zero(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        if (f(a) > 0) == (f(m) > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


for k in range(201):
    x = 2 * k / 200
    assert c2(x) <= math.cos(x) + 1e-15 <= c4(x) + 2e-15
Z2, Z4, Z = zero(c2, 1, 2), zero(c4, 1, 2), zero(math.cos, 1, 2)
assert abs(Z2 - math.sqrt(2)) < 1e-12 and abs(Z4 - 1.5924504340) < 1e-9 and abs(Z - math.pi / 2) < 1e-12
assert Z2 < Z < Z4 and abs(math.cos(2) + 0.4161468365) < 1e-10 and c4(2) == 1 - 2 + 16 / 24

ALT = ("On [0, 2] the graph of cos x lies between the parabola 1 - x^2/2 below and the quartic "
       "1 - x^2/2 + x^4/24 above. The three curves cross the x-axis at about 1.414, 1.571 and 1.592, so the zero "
       "of the cosine is trapped between the zeros of the two polynomials.")


@figure("n1-first-zero-cos", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def first_zero(c):
    c.axes(0, 2.1, -1.1, 1.15, xlabel="x", ylabel="", xticks=[0.5, 1, 2], yticks=[-1, -0.5, 0.5, 1])
    c.function(c2, 0, 2, color="ink", width=style.VECTOR, dash="dashed")
    c.function(c4, 0, 2, color="ink", width=style.VECTOR, dash="dotted")
    c.function(math.cos, 0, 2, color="accent")
    for z in (Z2, Z4):
        c.point((z, 0), r=1.5)
    c.point((Z, 0), color="accent", r=1.6)
    c.label((Z2, 0), r"\sqrt2", pos="below left", size="footnotesize")
    c.label((Z4, 0), "1.592", pos="above right", size="footnotesize")
    c.label((2, c2(2)), r"1 - \tfrac{x^2}{2}", pos="right", size="footnotesize")
    c.label((2, c4(2)), r"1 - \tfrac{x^2}{2} + \tfrac{x^4}{24}", pos="right", size="footnotesize")
    c.label((1.0, math.cos(1.0)), r"\cos x", pos="above right", color="accent", size="footnotesize")
