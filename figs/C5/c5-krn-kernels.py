"""C5, Chapter 11, fig:krn-kernels. The functions k(., y) on the real line for y = -1, 0.5 and 1: the linear kernel
xy, the polynomial kernel (1 + xy)^2 and the Gaussian kernel exp(-(x - y)^2 / 2) of width 1. Each function is a
point of the RKHS of its kernel. The program checks the values at the ends of the range that set the axes: 2 and 9
for x = -2 and y = -1."""

import math

import numpy as np

from mhb.figlib import FULL, figure

YS = [-1.0, 0.5, 1.0]
KERNELS = [lambda x, y: x * y, lambda x, y: (1 + x * y) ** 2, lambda x, y: math.exp(-(x - y) ** 2 / 2)]
XS = np.linspace(-2, 2, 161)
assert KERNELS[0](-2, -1) == 2 and KERNELS[1](-2, -1) == 9 and KERNELS[1](2, 1) == 9
assert max(KERNELS[1](x, y) for x in XS for y in YS) == 9
DASH = ["solid", "dashed", "dotted"]

ALT = ("Three panels over x from -2 to 2, each with three curves for y = -1, 0.5 and 1. Left, linear: three "
       "straight lines through the origin with slopes -1, 0.5 and 1. Middle, polynomial: three parabolas that "
       "equal 1 at x = 0, the steepest rising to 9. Right, Gaussian: three bell curves of height 1, centred at -1, "
       "0.5 and 1.")


@figure("c5-krn-kernels", size=(FULL, 2.2), panels=3, aspect="auto", alt=ALT)
def kernels(a, b, c):
    a.axes(-2.2, 2.2, -2.2, 2.2, xlabel="", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], over=0.3)
    b.axes(-2.2, 2.2, 0, 9.5, xlabel="", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[3, 6, 9],
           origin=(-2.2, 0), zero="", over=0.5)
    c.axes(-2.2, 2.2, 0, 1.1, xlabel="", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1],
           origin=(-2.2, 0), zero="", over=0.1)
    for p, k, title in zip((a, b, c), KERNELS, ("linear, $xy$", "polynomial, $(1 + xy)^2$",
                                               r"Gaussian, $e^{-(x - y)^2 / 2}$")):
        for n, y in enumerate(YS):
            p.curve([(x, k(x, y)) for x in XS], color=f"series{n + 1}", dash=DASH[n], width=0.9)
        p.caption = title
    a.label((2, 2), "y = 1", pos="right", color="series3", size="scriptsize")
    a.label((2, 1), "y = 0.5", pos="right", color="series2", size="scriptsize")
    a.label((2, -2), "y = -1", pos="right", color="series1", size="scriptsize")
