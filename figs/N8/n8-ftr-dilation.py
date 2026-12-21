"""N8, Chapter 5, fig:ftr-dilation. Dilation: e^{-pi x^2/delta^2} and its transform delta e^{-pi delta^2 xi^2}.

delta = 1/2 (solid) and delta = 2 (dashed). The transforms have the heights 1/2 and 2 at 0, and each has the integral
1, the value of the function at 0. The program computes the transforms by the midpoint rule at xi = 0, 0.4, 1 and
their integrals by the midpoint rule on [-10, 10].
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
DELTAS = (0.5, 2.0)


def f(d, x):
    return math.exp(-PI * x * x / (d * d))


def g(d, xi):
    return d * math.exp(-PI * d * d * xi * xi)


def mid(fun, a, b, m=40000):
    h = (b - a) / m
    return sum(fun(a + (k + 0.5) * h) for k in range(m)) * h


for d in DELTAS:
    for xi in (0, 0.4, 1):
        assert abs(mid(lambda x: f(d, x) * math.cos(2 * PI * x * xi), -20, 20) - g(d, xi)) < 1e-12
    assert abs(mid(lambda xi: g(d, xi), -10, 10) - 1) < 1e-12
assert g(0.5, 0) == 0.5 and g(2.0, 0) == 2.0

ALT = ("Two panels. Left: two Gaussians of height 1, a narrow one for delta = 1/2 (solid) and a wide one for "
       "delta = 2 (dashed). Right: their transforms, a low wide bell of height 1/2 (solid) and a tall narrow bell of "
       "height 2 (dashed).")


@figure("n8-ftr-dilation", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def dilation(left, right):
    left.axes(-3.1, 3.1, 0, 1.1, xlabel="x", ylabel="", xticks=[-3, -1, 1, 3], yticks=[1], origin=(-3.1, 0), over=0.15)
    right.axes(-3.1, 3.1, 0, 2.1, xlabel=r"\xi", ylabel="", xticks=[-3, -1, 1, 3], yticks=[0.5, 1, 2],
               yticklabels=[r"\tfrac12", "1", "2"], origin=(-3.1, 0), over=0.15)
    for d, dash, col in ((0.5, "solid", "series1"), (2.0, "dashed", "series2")):
        left.function(lambda x, d=d: f(d, x), -3, 3, n=400, color=col, width=0.9, dash=dash)
        right.function(lambda xi, d=d: g(d, xi), -3, 3, n=400, color=col, width=0.9, dash=dash)
    left.caption = r"$e^{-\pi x^2/\delta^2}$"
    right.caption = r"$\delta e^{-\pi \delta^2 \xi^2}$"
