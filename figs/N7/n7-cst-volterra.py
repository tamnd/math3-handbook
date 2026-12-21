"""N7, Chapter 10, fig:cst-volterra. The eigenfunctions cos((n - 1/2) pi x) of V* V for n = 1, ..., 4.

V* V is the integral operator with the kernel 1 - max(x, y), and its eigenvalues are 1/((n - 1/2)^2 pi^2). The
program applies the kernel to each function by the trapezoid rule on a fine grid and checks the eigenvalue equation,
the slope 0 at x = 0, the value 0 at x = 1 and the n - 1 sign changes inside the interval.
"""

import math

import numpy as np

from mhb.figlib import figure

N = 2000
XS = np.linspace(0, 1, N + 1)
W = np.full(N + 1, 1 / N)
W[0] = W[-1] = 1 / (2 * N)
KER = 1 - np.maximum.outer(XS, XS)
for n in range(1, 5):
    w = (n - 0.5) * math.pi
    u = np.cos(w * XS)
    assert np.max(np.abs(KER @ (W * u) - u / w ** 2)) < 1e-6
    assert abs(math.cos(w)) < 1e-15 and abs(math.cos(w * 1e-6) - 1) < 1e-10
    mids = np.cos(w * (np.arange(1000) + 0.5) / 1000) > 0
    assert int(np.sum(mids[1:] != mids[:-1])) == n - 1

ALT = ("Four curves on the interval from 0 to 1. Each starts at the value 1 with a horizontal tangent at x = 0 and "
       "ends at 0 at x = 1. The first falls as a quarter of a cosine wave. The second crosses the axis once, the "
       "third twice and the fourth three times inside the interval.")

COLORS = ["series1", "series2", "series3", "series4"]
DASHES = ["solid", "dashed", "dotted", "dash dot"]


@figure("n7-cst-volterra", size=(3.4, 2.0), aspect="auto", alt=ALT)
def volterra(c):
    c.axes(0, 1.08, -1.3, 1.3, xlabel="x", ylabel="", xticks=[0.5], yticks=[-1, 1], over=0.06)
    c.label((1, 0), "1", pos="below right", size="scriptsize", gap=2)
    for n in range(1, 5):
        c.function(lambda x, n=n: math.cos((n - 0.5) * math.pi * x), 0, 1, n=200, color=COLORS[n - 1],
                   dash=DASHES[n - 1], width=1.0)
    for n, (x, pos) in enumerate(((0.3, "above"), (2 / 3, "below"), (0.8, "above"), (4 / 7, "above")), start=1):
        c.label((x, math.cos((n - 0.5) * math.pi * x)), f"n = {n}", pos=pos, size="scriptsize",
                color=COLORS[n - 1], gap=2)
