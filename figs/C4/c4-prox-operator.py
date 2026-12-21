"""C4, Chapter 10, fig:prox-operator. The proximal operator of f(x) = max(-x, 2x) with lambda = 1/2.

The prox of f at v minimizes f(x) + (x - v)^2/(2 lambda). For v = 2 the minimizer is p = 1, where f is smooth with
f'(1) = 2 = (v - p)/lambda. For v = 1/2 the minimizer is the kink p = 0, and (v - p)/lambda = 1 lies in the
subdifferential [-1, 2] of f at 0 (prop:prox-characterization). The program checks both minimizers on a grid and the
characterization, and draws f, the quadratic (x - v)^2/(2 lambda) and their sum in each panel, with the minimizer of the
sum marked."""

import numpy as np

from mhb.figlib import FULL, figure

LAM = 0.5


def f(x):
    return max(-x, 2 * x)


def total(x, v):
    return f(x) + (x - v) ** 2 / (2 * LAM)


GRID = np.linspace(-3, 3, 600001)
for v, p in ((2.0, 1.0), (0.5, 0.0)):
    vals = np.maximum(-GRID, 2 * GRID) + (GRID - v) ** 2 / (2 * LAM)
    assert abs(GRID[np.argmin(vals)] - p) < 1e-5
assert (2.0 - 1.0) / LAM == 2.0 and -1 <= (0.5 - 0.0) / LAM <= 2

ALT = ("Two panels with x across from -1.5 to 2.5. In each, the graph of f(x) = max(-x, 2x) is a V with a kink at "
       "the origin, a dashed parabola centred at v is the quadratic term, and a solid curve is their sum, with its "
       "lowest point marked and its abscissa p marked on the axis. (a) v = 2: the lowest point of the sum is at "
       "x = 1, between the kink and v. (b) v = 0.5: "
       "the lowest point of the sum sits at the kink x = 0.")


def panel(c, v, p, where, vwhere):
    c.view(-1.8, 2.9, -0.5, 5.0)
    c.axes(-1.5, 2.5, 0, 4.5, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[2, 3, 4], over=0.2)
    c.function(f, -1.5, 2.25, color="ink", width=0.9)
    c.function(lambda x: (x - v) ** 2 / (2 * LAM), -1.5, 2.5, ymax=4.5, color="series1", width=0.8, dash="dashed")
    c.function(lambda x: total(x, v), -1.5, 2.5, ymax=4.5, color="series2", width=1.2)
    c.point((v, 0), color="series1", r=1.5)
    c.label((v, 0), "v", pos=vwhere, size="footnotesize")
    c.point((p, total(p, v)), color="series2", r=1.8)
    c.segment((p, 0), (p, total(p, v)), color="muted", width=0.4, dash="dotted")
    c.point((p, 0), color="series2", r=1.5)
    c.label((p, 0), "p", pos=where, color="series2", size="footnotesize")


@figure("c4-prox-operator", size=(FULL, 2.4), panels=2, alt=ALT)
def operator(a, b):
    panel(a, 2.0, 1.0, "below right", "above right")
    a.caption = r"$v = 2$, prox $= 1$"
    panel(b, 0.5, 0.0, "below left", "below")
    b.caption = r"$v = 1/2$, prox $= 0$"
