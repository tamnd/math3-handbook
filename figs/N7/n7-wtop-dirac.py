"""N7, Chapter 7, fig:wtop-dirac. Point masses delta_{1/n} paired with a continuous function.

The function u(x) = 0.55 + 0.3 sin(6 x) - 0.2 x is continuous on [0, 1]. The point mass delta_{1/n} pairs with u to
u(1/n), and u(1/n) tends to u(0) = 0.55. The figure draws u, the spikes at 1/n for n = 1 to 8, and the values u(1/n).
The program checks the convergence of the values and that the distance |u(1/n) - u(0)| is at most the Lipschitz bound
2 / n of u.
"""

import math

from mhb.figlib import FULL, figure

NMAX = 8


def u(x):
    return 0.55 + 0.3 * math.sin(6 * x) - 0.2 * x


LIP = 0.3 * 6 + 0.2
for n in range(1, 2001):
    assert abs(u(1 / n) - u(0)) <= LIP / n + 1e-15
assert abs(u(1 / 2000) - u(0)) < 1e-3

ALT = ("The graph of a continuous function u on the interval from 0 to 1. At the points 1, 1/2, ..., 1/8 short "
       "upward arrows from the axis stand for the point masses, and thin dashed lines go up from them to dots on the "
       "graph of u. The dots crowd towards the hollow dot at height u(0) above the origin.")


@figure("n7-wtop-dirac", size=(FULL, 2.0), aspect="auto", alt=ALT)
def dirac(c):
    c.axes(0, 1.08, 0, 1.05, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], yticks=[0.25, 1], over=0.04, zero="")
    c.function(u, 0, 1, n=400, color="ink", width=1.0)
    for n in range(1, NMAX + 1):
        x = 1 / n
        c.arrow((x, 0), (x, 0.14), color="series1", width=0.9)
        c.segment((x, 0.14), (x, u(x)), color="muted", width=0.4, dash="dashed")
        c.point((x, u(x)), r=1.4, color="series2")
    c.point((0, u(0)), r=1.6, color="series2", hollow=True)
    c.label((0, u(0)), "u(0)", pos="left", size="scriptsize", color="series2", gap=3)
    c.label((1, 0.14), r"\delta_1", pos="right", size="scriptsize", color="series1", gap=2)
    c.label((0.5, 0.14), r"\delta_{1/2}", pos="right", size="scriptsize", color="series1", gap=2)
    c.label((0.75, u(0.75)), "u", pos="above", size="scriptsize", gap=3)
