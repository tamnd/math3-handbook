"""N20, Chapter 12, fig:scon-blowdown. The graphs of u(rx)/r for r = 1, 3, 10 and two functions u.

The program checks the distance to the limits: at most 1/r from x/2 for u = x/2 + sin x, and at most 1/r from |x| for u = sqrt(1 + x^2).
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(-3, 3, 601)
RS = (1, 3, 10)


def one(x):
    return x / 2 + np.sin(x)


def two(x):
    return np.sqrt(1 + x * x)


for r in RS:
    assert np.abs(one(r * X) / r - X / 2).max() <= 1 / r + 1e-12
    assert np.abs(two(r * X) / r - np.abs(X)).max() <= 1 / r + 1e-12
ALT = ("Two panels with three curves each, for r = 1, 3 and 10. (a) Waves around a rising line. For larger r the waves are shorter and "
       "lower, and the curve for r = 10 is near the line. (b) Three curves with a lowest point above the origin, at the heights 1, "
       "one third and one tenth. They come near to the graph of |x|, which has a corner.")


@figure("n20-scon-blowdown", size=(FULL * 0.95, 2.35), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.aspect = b.aspect = "auto"
    a.axes(-3, 3, -2.3, 2.6, xlabel="x", ylabel="", xticks=(-3, 3), yticks=(), over=0.3, zero="")
    b.axes(-3, 3, 0, 3.2, xlabel="x", ylabel="", xticks=(-3, 3), yticks=(1,), over=0.3)
    for r, color, width in ((1, "series1", 1.2), (3, "series2", 1.2), (10, "series3", 1.2)):
        x = X if r > 1 else X[::4]
        a.path(np.stack([x, one(r * x) / r], axis=1), color=color, width=width)
        b.path(np.stack([X[::4], two(r * X[::4]) / r], axis=1), color=color, width=width)
    b.path([(-3, 3), (0, 0), (3, 3)], color="ink", width=0.6, dash="dashed")
    a.path([(-3, -1.5), (3, 1.5)], color="ink", width=0.6, dash="dashed")
    b.label((-2.0, 1.1), "r = 1", pos="center", color="series1")
    b.label((-2.0, 0.72), "r = 3", pos="center", color="series2")
    b.label((-2.0, 0.34), "r = 10", pos="center", color="series3")
    a.caption = r"$u = \frac x2 + \sin x$"
    b.caption = r"$u = \sqrt{1 + x^2}$"
