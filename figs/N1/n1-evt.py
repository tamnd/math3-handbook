"""N1, Chapter 6, fig:int-evt. A continuous function on a closed interval takes a largest and a smallest value.

The function f(x) = 1.2 + 1.5 x - 1.1 x^2 + 0.2 x^3 on [a, b] = [0, 3.3]. Its largest value M = f(c) is taken at c =
0.905 and its smallest value m = f(d) at d = 2.761. The dashed lines at heights M and m enclose the whole graph. The
program finds the extremes on a fine grid and checks them against the two points.
"""

import math

from mhb.figlib import WIDE, figure, style


def f(x):
    return 1.2 + 1.5 * x - 1.1 * x * x + 0.2 * x ** 3


C = (2.2 - math.sqrt(1.24)) / 1.2
D = (2.2 + math.sqrt(1.24)) / 1.2
B = 3.3
GRID = [B * i / 3300 for i in range(3301)]
assert abs(max(f(x) for x in GRID) - f(C)) < 1e-5 and abs(min(f(x) for x in GRID) - f(D)) < 1e-5
assert abs(C - 0.905) < 1e-3 and abs(D - 2.761) < 1e-3


@figure("n1-evt", size=(WIDE, 2.2), aspect="auto", alt="A curve over a closed interval that rises to a peak and then falls to a valley before it rises again; a dashed line touches the peak and another touches the valley.")
def evt(c):
    c.axes(0, 3.6, 0.6, 2.1, xlabel="x", ylabel="", origin=(0, 0.6), xticks=[0, C, D, B], xticklabels=[r"$a$", r"$c$", r"$d$", r"$b$"], yticks=[f(D), f(C)], yticklabels=[r"$m$", r"$M$"])
    c.segment((0, f(C)), (3.5, f(C)), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, f(D)), (3.5, f(D)), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((C, 0.6), (C, f(C)), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((D, 0.6), (D, f(D)), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((B, 0.6), (B, f(B)), color="muted", width=style.CONSTR, dash="dotted")
    c.function(f, 0, B, color="accent")
    c.point((0, f(0)), color="accent", r=1.5)
    c.point((B, f(B)), color="accent", r=1.5)
    c.point((C, f(C)), r=1.6)
    c.point((D, f(D)), r=1.6)
