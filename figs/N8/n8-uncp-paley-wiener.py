"""N8, Chapter 11, fig:uncp-paley-wiener. Two band-limited functions and the growth of their extensions.

F(x) = sin(2 pi M x)/(2 pi M x) has the highest frequency M. On the imaginary axis F(iy) = sinh(2 pi M y)/(2 pi M y).
The program checks F(iy) against the integral of exp(-2 pi y xi)/(2M) over [-M, M] by Simpson's rule, the values
ln F(2i) = 3.752 and 9.342 for M = 1/2 and M = 1, and that ln F(iy) < 2 pi M y.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def simpson(h, a, b, m):
    d = (b - a) / m
    return (h(a) + h(b) + sum((4 if j % 2 else 2) * h(a + j * d) for j in range(1, m))) * d / 3


def sinc(m, x):
    t = 2 * PI * m * x
    return 1.0 if abs(t) < 1e-12 else math.sin(t) / t


def growth(m, y):
    t = 2 * PI * m * y
    return 0.0 if t < 1e-9 else math.log(math.sinh(t) / t)


for m, w in ((0.5, 3.752), (1, 9.342)):
    assert round(growth(m, 2), 3) == w
    for y in (0.3, 1, 2):
        integral = simpson(lambda xi: math.exp(-2 * PI * y * xi) / (2 * m), -m, m, 2000)
        assert abs(math.log(integral) - growth(m, y)) < 1e-9
        assert growth(m, y) < 2 * PI * m * y

ALT = ("Two panels. Left: sin(pi x)/(pi x), solid, with zeros at the nonzero integers, and sin(2 pi x)/(2 pi x), "
       "dashed, with zeros at the nonzero multiples of 1/2. Right: ln F(iy) for both functions on the interval from "
       "0 to 2, with the values 3.752 and 9.342 at y = 2. Each curve stays below a dotted line through 0, of slope "
       "pi and of slope 2 pi, and becomes nearly parallel to it.")


@figure("n8-uncp-paley-wiener", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def paley_wiener(left, right):
    left.axes(-3.2, 3.2, -0.3, 1.1, xlabel="x", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[1], over=0.25, zero="",
              bare=("x-1", "x1"))
    right.axes(0, 2, 0, 13, xlabel="y", ylabel="", xticks=[1, 2], yticks=[PI, 2 * PI, 4 * PI],
               yticklabels=[r"\pi", r"2\pi", r"4\pi"], over=0.2)
    for m, col, dash in ((0.5, "series1", "solid"), (1, "series2", "dashed")):
        left.function(lambda x, m=m: sinc(m, x), -3.2, 3.2, n=400, color=col, width=1.0, dash=dash)
        right.function(lambda y, m=m: growth(m, y), 0, 2, n=200, color=col, width=1.0, dash=dash)
        right.segment((0, 0), (2, 4 * PI * m), color="ink", width=0.7, dash="dotted")
        right.point((2, growth(m, 2)), color=col, r=1.5)
    left.label((0.6, sinc(0.5, 0.6)), r"M = \tfrac12", pos="above right", size="scriptsize", color="series1", gap=2)
    left.label((-0.3, sinc(1, 0.3)), "M = 1", pos="left", size="scriptsize", color="series2", gap=8)
    right.label((1.45, growth(0.5, 1.45)), r"M = \tfrac12", pos="below right", size="scriptsize",
                color="series1", gap=2)
    right.label((1.45, growth(1, 1.45)), "M = 1", pos="below right", size="scriptsize", color="series2", gap=2)
