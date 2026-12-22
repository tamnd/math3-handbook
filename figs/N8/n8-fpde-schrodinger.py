"""N8, Chapter 12, fig:fpde-schrodinger. The density |u|^2 of a Gaussian wave packet with k = 1.

|u(x, t)|^2 = (1 + 16 pi^2 t^2)^(-1/2) exp(-2 pi (x - 4 pi k t)^2/(1 + 16 pi^2 t^2)) at t = 0, 0.1 and 0.25. The program
checks the centers 0, 1.257 and 3.142, the heights 1, 0.623 and 0.303, the areas 1/sqrt(2), and the formula for u
against the inverse transform of e^(-4 pi^2 i t xi^2) e^(-pi (xi - k)^2).
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI, k = math.pi, 1.0
TS = ((0.0, 0.0, 1.0, "series1"), (0.1, 1.257, 0.623, "series2"), (0.25, 3.142, 0.303, "series3"))


def density(t):
    v = 1 + 16 * PI ** 2 * t * t
    return lambda x: math.exp(-2 * PI * (x - 4 * PI * k * t) ** 2 / v) / math.sqrt(v)


def by_transform(x, t, h=0.005):
    s = 0
    for j in range(-1000, 1401):
        xi = j * h
        s += cmath.exp(complex(-PI * (xi - k) ** 2, -4 * PI ** 2 * t * xi * xi + 2 * PI * x * xi))
    return s * h


for t, mid, top, _ in TS:
    d = density(t)
    assert round(4 * PI * k * t, 3) == mid and round(d(4 * PI * k * t), 3) == top
    assert abs(sum(d(-20 + 0.01 * j) for j in range(5001)) * 0.01 - 1 / math.sqrt(2)) < 1e-9
    for x in (0.2, 1.5, 3.0):
        assert abs(abs(by_transform(x, t)) ** 2 - d(x)) < 1e-9

ALT = ("For x from -2 to 7, three bumps. At t = 0 the bump has the height 1 and the center 0, and a dashed "
       "oscillating curve, the real part of the function, stays between plus and minus the square root of the bump. "
       "At t = 0.1 the bump has the height 0.623 and the center 1.257. At t = 0.25 it is broad, with the height "
       "0.303 and the center 3.142.")


@figure("n8-fpde-schrodinger", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def schrodinger(c):
    c.axes(-2, 7, -0.6, 1.1, xlabel="x", ylabel="", xticks=[-1, 1.257, 3.142, 5],
           xticklabels=["-1", "1.26", "3.14", "5"],
           yticks=[-0.5, 0.5, 1], over=0.15, origin=(-2, 0))
    c.function(lambda x: math.exp(-PI * x * x) * math.cos(2 * PI * k * x), -2, 2, n=500, color="muted", width=0.7,
               dash="dashed")
    for t, _, _, col in TS:
        c.function(density(t), -2, 7, n=700, color=col, width=1.0)
    c.label((0.2, 0.9), "t = 0", pos="right", size="scriptsize", color="series1", gap=4)
    c.label((1.6, density(0.1)(1.6)), "t = 0.1", pos="above right", size="scriptsize", color="series2", gap=3)
    c.label((3.9, density(0.25)(3.9)), "t = 0.25", pos="above right", size="scriptsize", color="series3", gap=3)
