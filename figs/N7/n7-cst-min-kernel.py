"""N7, Chapter 10, fig:cst-min-kernel. The kernel min(x, y) and the eigenfunctions of its operator V V*.

The eigenvalues of the operator with the kernel min(x, y) on L^2[0, 1] are 1/((n - 1/2)^2 pi^2), with the
eigenfunctions sqrt 2 sin((n - 1/2) pi x). The program checks the eigenvalue equation by the trapezoid rule, the
value 0 at x = 0 and the slope 0 at x = 1, and that the trace sum_n 1/((n - 1/2)^2 pi^2) is 1/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 2000
XS = np.linspace(0, 1, N + 1)
W = np.full(N + 1, 1 / N)
W[0] = W[-1] = 1 / (2 * N)
KER = np.minimum.outer(XS, XS)
for n in range(1, 4):
    w = (n - 0.5) * math.pi
    u = math.sqrt(2) * np.sin(w * XS)
    assert np.max(np.abs(KER @ (W * u) - u / w ** 2)) < 1e-6
    assert abs(u[0]) < 1e-15 and abs(math.cos(w)) < 1e-15
K = np.arange(1, 200001)
assert abs(float(np.sum(1 / ((K - 0.5) ** 2 * math.pi ** 2))) - 0.5) < 1e-5

YS = [0.25, 0.5, 0.75, 1.0]

ALT = ("Two panels. Left: four broken lines on the interval from 0 to 1, for y = 0.25, 0.5, 0.75 and 1. Each "
       "rises along the diagonal with slope 1 from the origin up to x = y and is flat after, at the height y. "
       "Right: three curves that start at 0 at x = 0 and end with a horizontal tangent at x = 1. The first rises "
       "as a quarter of a sine wave to sqrt 2. The second and third oscillate once and twice before they end.")

COLORS = ["series1", "series2", "series3"]
DASHES = ["solid", "dashed", "dotted"]


@figure("n7-cst-min-kernel", size=(FULL * 0.95, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def min_kernel(a, b):
    a.axes(0, 1.08, 0, 1.1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    for y in YS:
        a.curve([(0, 0), (y, y), (1, y)], color="ink", width=0.9)
        a.label((1, y), f"y = {y:g}", pos="right", size="scriptsize", gap=2)
    b.axes(0, 1.08, -1.6, 1.6, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.06)
    for n in range(1, 4):
        b.function(lambda x, n=n: math.sqrt(2) * math.sin((n - 0.5) * math.pi * x), 0, 1, n=200,
                   color=COLORS[n - 1], dash=DASHES[n - 1], width=1.0)
        pos = {1: "above right", 2: "right", 3: "below right"}[n]
        b.label((1, math.sqrt(2) * math.sin((n - 0.5) * math.pi)), f"n = {n}", pos=pos, size="scriptsize",
                color=COLORS[n - 1], gap=2)
