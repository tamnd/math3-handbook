"""G1, Chapter 12, fig:fsp-uniform. A ball of radius eps about f for the uniform metric on C(R, R).

The band is the set of the points (x, y) with |y - f(x)| < eps over the whole drawn line, with
f(x) = 0.6 sin(0.8 x) and eps = 0.5. The map g = f + 0.3 sin(2 x) + 0.25 max(0, |x| - 3)^2 stays in the band over
[-3, 3] and leaves it far out, so g is not in the ball. The program checks both facts.
"""

import math

from mhb.figlib import FULL, figure

EPS = 0.5
A = 5.0


def f(x):
    return 0.6 * math.sin(0.8 * x)


def g(x):
    return f(x) + 0.3 * math.sin(2 * x) + 0.25 * max(0.0, abs(x) - 3) ** 2


GRID = [-A + 2 * A * k / 400 for k in range(401)]
assert all(abs(g(x) - f(x)) < EPS for x in GRID if abs(x) <= 3)
assert abs(g(A) - f(A)) > EPS and abs(g(-A) - f(-A)) > EPS
ALT = ("Axes with the graph of a wave f over the whole drawn line, inside a shaded band of constant height around "
       "it. A dashed graph g stays inside the band between x = -3 and x = 3, and rises out of the band on both "
       "sides beyond these points.")


@figure("g1-fsp-uniform", size=(FULL * 0.7, 1.9), aspect="auto", alt=ALT)
def uniform(c):
    c.axes(-A, A + 0.3, -1.4, 1.9, xticks=[-3, 3], yticks=(), zero="", halo=True)
    up = [(x, f(x) + EPS) for x in GRID]
    lo = [(x, f(x) - EPS) for x in reversed(GRID)]
    c.region(up + lo, color="accent", k=0.85, edge="accent", width=0.5)
    c.function(f, -A, A, color="ink", width=1.1)
    c.function(g, -A, A, ymax=1.85, color="muted", width=1.0, dash="dashed")
    c.label((A, f(A)), "f", pos="right", size="scriptsize")
    c.label((-4.6, g(-4.6)), "g", pos="right", size="scriptsize", color="muted")
    c.view(-A - 0.4, A + 1.0, -1.5, 2.1)
