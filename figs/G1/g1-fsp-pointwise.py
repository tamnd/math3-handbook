"""G1, Chapter 12, fig:fsp-pointwise. A basic neighbourhood of f in the topology of pointwise convergence.

On [0, 1] the map f(x) = 0.55 + 0.2 sin(2 pi x) has three windows, open intervals of half height 0.12 around
f(x_i) at x_1 = 0.2, x_2 = 0.5 and x_3 = 0.8. The map g = f + 0.3 sin(10 pi x) agrees with f at the three
points, so it passes through the windows, and it is far from f between them. The program checks both facts.
"""

import math

from mhb.figlib import FULL, figure

XS = [0.2, 0.5, 0.8]
H = 0.12


def f(x):
    return 0.55 + 0.2 * math.sin(2 * math.pi * x)


def g(x):
    return f(x) + 0.3 * math.sin(10 * math.pi * x)


assert all(abs(g(x) - f(x)) < H / 2 for x in XS)
assert max(abs(g(k / 100) - f(k / 100)) for k in range(101)) > 0.25
assert all(0 < g(k / 100) < 1.1 for k in range(101))
ALT = ("Axes over the interval from 0 to 1. A smooth curve f, and three short shaded windows at the points x_1, "
       "x_2 and x_3, each an open interval around the value of f. A second curve g wiggles far above and below f, "
       "and passes through each of the three windows.")


@figure("g1-fsp-pointwise", size=(FULL * 0.7, 2.0), aspect="auto", alt=ALT)
def pointwise(c):
    c.axes(0, 1.05, 0, 1.1, xticks=(), yticks=())
    for i, x in enumerate(XS, 1):
        c.region([(x - 0.012, f(x) - H), (x + 0.012, f(x) - H), (x + 0.012, f(x) + H), (x - 0.012, f(x) + H)],
                 color="accent", k=0.7, edge="accent", width=0.6)
        c.segment((x, 0), (x, f(x) - H), color="muted", width=0.4, dash="dashed")
        c.label((x, 0), f"x_{i}", pos="below", size="scriptsize")
    c.function(f, 0, 1, color="ink", width=1.1)
    c.function(g, 0, 1, color="muted", width=0.9, dash="dashed")
    c.label((1, f(1)), "f", pos="right", size="scriptsize")
    c.label((0.95, g(0.95)), "g", pos="right", size="scriptsize", color="muted")
    c.view(-0.05, 1.45, -0.12, 1.5)
