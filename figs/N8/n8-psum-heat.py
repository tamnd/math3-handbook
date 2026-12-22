"""N8, Chapter 7, fig:psum-heat. The heat kernel H_1 of the circle as a sum of Gaussians.

H_1(theta) = sum_n e^{-n^2} e^{i n theta} is the sum of sqrt(pi) e^{-(theta - 2 pi k)^2/4} over k. The program checks
the two formulas against each other, and the numbers H_1(0) = 1.77264, sqrt(pi) = 1.77245, H_1(pi) = 0.30063 and
0.15031 of the caption.
"""

import math

from mhb.figlib import figure

PI = math.pi


def H(t):
    return 1 + 2 * sum(math.exp(-n * n) * math.cos(n * t) for n in range(1, 12))


def G(k):
    return lambda t: math.sqrt(PI) * math.exp(-(t - 2 * PI * k) ** 2 / 4)


for j in range(61):
    t = -PI + 2 * PI * j / 60
    assert abs(H(t) - sum(G(k)(t) for k in range(-4, 5))) < 1e-13
assert round(H(0), 5) == 1.77264 and round(G(0)(0), 5) == 1.77245
assert round(H(PI), 5) == 0.30063 and round(G(0)(PI), 5) == round(G(1)(PI), 5) == 0.15031

ALT = ("Graphs over the interval from -pi to pi. The solid curve is the heat kernel, a bump of height 1.77 at 0 that "
       "falls to 0.30 at both ends. A dashed Gaussian around 0 lies just under it and falls to 0.15 at the ends. Two "
       "more dashed Gaussians, around 2 pi and -2 pi, enter from the ends, where they also have the value 0.15.")


@figure("n8-psum-heat", size=(4.6, 2.1), aspect="auto", alt=ALT)
def heat(c):
    c.axes(-PI, PI, 0, 1.95, xlabel=r"\theta", ylabel="", xticks=[-PI, 0, PI], xticklabels=[r"-\pi", "0", r"\pi"],
           yticks=[0.5, 1, 1.5], over=0.25, zero="", halo=("y0.5", "y1", "y1.5"))
    c.function(H, -PI, PI, n=300, color="series1", width=1.0)
    for k in (-1, 0, 1):
        c.function(G(k), -PI, PI, n=300, color="series2", width=0.8, dash="dashed")
    c.label((1.1, H(1.1)), "H_1", pos="right", size="scriptsize", color="series1", gap=4)
    c.label((1.5, G(0)(1.5)), "k = 0", pos="below left", size="scriptsize", color="series2", gap=3)
    c.label((2.35, G(1)(2.35)), "k = 1", pos="below", size="scriptsize", color="series2", gap=3)
    c.label((-2.35, G(-1)(-2.35)), "k = -1", pos="below", size="scriptsize", color="series2", gap=3)
