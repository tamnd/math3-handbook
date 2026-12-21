"""N7, Chapter 9, fig:fred-nystrom. Nystrom's method for f - 2 A f = 1, with A the operator of the kernel xy.

With the trapezoid rule on n equally spaced nodes, h = 1/(n - 1), the rule integrates y exactly and gives
1/3 + h^2/6 for the integral of y^2. So the Nystrom solution is 1 + 2 c_n x with c_n = (1/2) / (1 - 2 (1/3 + h^2/6)),
against the exact solution 1 + 3x. The program solves the Nystrom system directly for n = 4, 8, 16 and checks the
values 4.375, 4.0625 and 4.013393 at x = 1, and that the error at x = 1 behaves like 3 h^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LAM = 2.0
NS = (4, 8, 16)


def nystrom(n):
    x = np.linspace(0, 1, n)
    w = np.full(n, 1 / (n - 1))
    w[0] = w[-1] = 0.5 / (n - 1)
    a = np.eye(n) - LAM * np.outer(x, w * x)
    f = np.linalg.solve(a, np.ones(n))
    return x, f, lambda t: 1 + LAM * t * np.sum(w * x * f)


def c_n(n):
    h = 1 / (n - 1)
    return 0.5 / (1 - LAM * (1 / 3 + h * h / 6))


for n, v in zip(NS, (4.375, 4.0625, 4.013393)):
    x, f, interp = nystrom(n)
    assert abs(interp(1.0) - (1 + LAM * c_n(n))) < 1e-12 and abs(interp(1.0) - v) < 5e-7
    assert np.allclose(f, 1 + LAM * c_n(n) * x)
ERR_NS = [4, 8, 16, 32, 64, 128, 256, 512, 1024]
ERRS = [LAM * c_n(n) - 3 for n in ERR_NS]
assert abs(ERRS[-1] / (3 / (ERR_NS[-1] - 1) ** 2) - 1) < 0.01

ALT = ("Two panels. Left: over x from 0 to 1, the exact solution 1 + 3x as a grey line from 1 to 4, and the Nystrom "
       "solutions on 4, 8 and 16 nodes as coloured lines that start at 1 and end at 4.375, 4.0625 and 4.0134, with "
       "dots at the nodes. Right: on logarithmic scales, the error at x = 1 against the number of nodes from 4 to "
       "1024. The points lie on a line of slope -2, so the error falls like the square of the step.")


@figure("n7-fred-nystrom", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def nystrom_fig(left, right):
    left.axes(0, 1.08, 0, 4.7, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3, 4], over=0.06)
    left.segment((0, 1), (1, 4), color="muted", width=1.6)
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        x, f, interp = nystrom(n)
        left.segment((0, interp(0.0)), (1, interp(1.0)), color=col, width=0.8)
        for t, v in zip(x, f):
            left.point((t, v), r=1.1, color=col)
        left.label((1, interp(1.0)), f"n = {n}", pos=("right", "right", "below right")[i], size="scriptsize",
                   color=col, gap=2 + 5 * (i == 0))
    left.label((0.3, 1.9), "1 + 3x", pos="below right", size="scriptsize", color="muted")
    left.caption = r"solutions for $\lambda = 2$"
    lx = [math.log10(n) for n in ERR_NS]
    ly = [math.log10(e) for e in ERRS]
    right.axes(0.4, 3.2, -6.3, 0.2, xlabel="n", ylabel="", xticks=[1, 2, 3],
               xticklabels=["10", "10^2", "10^3"], yticks=[-6, -4, -2, 0],
               yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], origin=(0.4, -6.3), over=0.1, zero="")
    right.polyline(list(zip(lx, ly)), color="series1", width=0.8)
    for p in zip(lx, ly):
        right.point(p, r=1.3, color="series1")
    right.label((2.2, ly[5]), r"\approx 3 h^2", pos="above right", size="scriptsize", color="series1", gap=4)
    right.caption = "error at $x = 1$"
