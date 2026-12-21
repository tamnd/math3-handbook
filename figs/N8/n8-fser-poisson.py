"""N8, Chapter 1, fig:fser-poisson. The Poisson kernel and its Fourier coefficients.

P_r(theta) = (1 - r^2)/(1 - 2 r cos(theta) + r^2) for r = 0.5, 0.8 and 0.95. Its peak P_r(0) = (1 + r)/(1 - r) is 3, 9
and 39; its smallest value P_r(pi) = (1 - r)/(1 + r) is 1/3, 1/9 and 1/39. The right panel shows the coefficients
r^|n| for |n| <= 10. The program computes the coefficients by the trapezoid rule with 1024 points, checks them against
r^|n|, and checks that the mean of P_r, the coefficient c_0, is 1.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
RS = ((0.5, "series1", "dashed"), (0.8, "series2", "dotted"), (0.95, "series3", "solid"))


def P(r):
    return lambda t: (1 - r * r) / (1 - 2 * r * math.cos(t) + r * r)


def at_height(r, p):
    """The theta > 0 with P_r(theta) = p, from cos(theta) = (1 + r^2 - (1 - r^2)/p)/(2r)."""
    return math.acos((1 + r * r - (1 - r * r) / p) / (2 * r))


M = 1024
for r, peak in ((0.5, 3), (0.8, 9), (0.95, 39)):
    assert abs(P(r)(0) - peak) < 1e-9 and abs(P(r)(PI) - 1 / peak) < 1e-12
    for n in range(-10, 11):
        c = sum(P(r)(2 * PI * j / M) * cmath.exp(-2j * PI * n * j / M) for j in range(M)) / M
        assert abs(c - r ** abs(n)) < 1e-12

ALT = ("Two panels. Left: the Poisson kernel P_r on the interval from -pi to pi for r = 0.5, 0.8 and 0.95: bumps "
       "centred at 0 with peaks 3, 9 and 39, flat and close to 0 away from 0, sharper as r grows. Right: its Fourier "
       "coefficients r^|n| for n from -10 to 10, three tents of dots, each 1 at n = 0 and falling geometrically on "
       "both sides, slowest for r = 0.95.")


@figure("n8-fser-poisson", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def poisson(left, right):
    left.axes(-PI - 0.1, PI + 0.4, 0, 40, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=[r"-\pi", r"\pi"], yticks=[3, 9, 39], over=0.3, zero="")
    for r, col, dash in RS:
        left.function(P(r), -PI, PI, n=800, color=col, width=0.8 if r < 0.9 else 1.0, dash=dash)
    for r, height, col in ((0.95, 20, "series3"), (0.8, 8, "series2"), (0.5, 2, "series1")):
        t = at_height(r, height)
        left.label((t, P(r)(t)), f"r = {r}", pos="right", size="scriptsize", color=col, gap=3)
    left.caption = "$P_r$"
    right.axes(-10.8, 10.8, 0, 1.1, xlabel="n", ylabel="", xticks=[-10, -5, 0, 5, 10], yticks=[0.5, 1], over=0.6,
               zero="", halo=("y0.5", "y1"))
    for r, col, dash in RS:
        right.polyline([(n, r ** abs(n)) for n in range(-10, 11)], color=col, width=0.5, dash=dash)
        for n in range(-10, 11):
            right.point((n, r ** abs(n)), r=1.1, color=col)
    right.caption = r"the coefficients $r^{|n|}$"
