"""N5, Chapter 8, fig:harm-half-plane.

The Poisson kernel Q_y(x) = y/(pi (x^2 + y^2)) of the upper half plane for -3 <= x <= 3 and y = 0.25, 0.5, 1. The
peaks 1/(pi y) are 1.27, 0.64 and 0.32, and each curve has the integral 1 over R.

The method: the program checks the rounded peaks, and the integral (2/pi) arctan(L/y) over [-L, L] against a
midpoint sum for L = 50, which tends to 1 as L grows.
"""

import math

from mhb.figlib import HALF, figure

YS = [0.25, 0.5, 1.0]


def q(y, x):
    return y / (math.pi * (x * x + y * y))


assert [round(q(y, 0), 2) for y in YS] == [1.27, 0.64, 0.32]
for y in YS:
    n, big = 200000, 50.0
    s = sum(q(y, -big + 2 * big * (k + 0.5) / n) for k in range(n)) * 2 * big / n
    assert abs(s - 2 / math.pi * math.atan(big / y)) < 1e-6
    assert abs(2 / math.pi * math.atan(1e9 / y) - 1) < 1e-8
ALT = ("A graph over x from -3 to 3 of three bell-shaped curves centred at 0. The narrowest peaks at about 1.27, "
       "the middle one at 0.64, and the widest and lowest at 0.32.")
STYLE = [("series1", "solid"), ("series2", "dashed"), ("series3", "dotted")]


@figure("n5-harm-half-plane", size=(HALF, 2.0), aspect="auto", alt=ALT)
def half_plane(a):
    a.view(-3.75, 3.6, -0.2, 1.45)
    a.axes(-3.2, 3.2, 0, 1.35, xlabel="x", ylabel="", xticks=[-3, -1, 0, 1, 3], yticks=[0.32, 0.64, 1.27],
           origin=(-3.2, 0), zero="", over=0.12)
    for y, (c, d) in zip(YS, STYLE):
        a.function(lambda x, y=y: q(y, x), -3, 3, n=600, color=c, width=0.9, dash=d)
    a.label((0.17, q(0.25, 0.17)), "y = 0.25", pos="right", size="scriptsize", color="series1")
    a.label((1.6, q(1.0, 1.6)), "y = 1", pos="above right", size="scriptsize", color="series3")
