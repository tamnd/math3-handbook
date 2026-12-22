"""N7, Chapter 12, fig:lcvx-delta. Two families of functions of area 1 that tend to delta.

Left: n 1_[0, 1/n] for n = 1, 4 and 16. Right: the Gaussians exp(-x^2 / (2 s^2)) / (s sqrt(2 pi)) for s = 1, 0.3
and 0.1, with the peaks 1/(s sqrt(2 pi)). The program checks that each Gaussian has area 1 on [-8 s, 8 s] by
Simpson's rule.
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 4, 16)
SS = (1.0, 0.3, 0.1)
COL = ("series1", "series2", "series3")
DASH = ("solid", "dashed", "dotted")


def gauss(x, s):
    return math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n))) * h / 3


for _s in SS:
    assert abs(simpson(lambda x: gauss(x, _s), -8 * _s, 8 * _s) - 1) < 1e-12
PEAK = [gauss(0, s) for s in SS]
assert abs(PEAK[2] - 3.98942) < 1e-5

ALT = ("Two panels. Left: three rectangles standing on the axis with their left sides at 0: one of width 1 and "
       "height 1, one of width 1/4 and height 4, and a thin one of width 1/16 and height 16. Right: three bell "
       "curves centred at 0. The widest is low, about 0.4 high; the next is narrower and about 1.3 high; the "
       "narrowest is a sharp spike about 4 high.")


@figure("n7-lcvx-delta", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def delta(a, b):
    a.axes(-0.5, 1.5, 0, 17, xlabel="x", ylabel="", xticks=[0, 1], yticks=[1, 4, 16], origin=(-0.5, 0),
           over=0.08, zero="")
    for n, col, d in zip(NS, COL, DASH):
        a.path([(0, 0), (0, n), (1 / n, n), (1 / n, 0)], color=col, dash=d, width=1.2)
        a.label((1 / n, n), f"n = {n}", pos="right", size="scriptsize", color=col, gap=2)
    b.axes(-3, 3, 0, 4.4, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[1, 2, 3, 4], origin=(-3, 0),
           over=0.15, zero="")
    for s, col, d in zip(SS, COL, DASH):
        b.function(lambda x, s=s: gauss(x, s), -3, 3, n=600, color=col, dash=d)
    b.label((1.0, gauss(1.0, 1.0)), "s = 1", pos="above right", size="scriptsize", color="series1", gap=2)
    b.label((0.3, gauss(0.3, 0.3)), "s = 0.3", pos="right", size="scriptsize", color="series2", gap=3)
    b.label((0.08, PEAK[2]), "s = 0.1", pos="right", size="scriptsize", color="series3", gap=3)
