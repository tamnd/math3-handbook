"""G1, Chapter 12, fig:fsp-compact. A basic neighbourhood B_K(f, eps) for the topology of compact convergence.

With f(x) = 0.6 sin(0.8 x), eps = 0.5 and K = [-2, 2], only the part of the band over K counts. The map
g = f + 0.3 sin(2 x) + 0.15 max(0, |x| - 2)^2 stays in the band over K and leaves the band of the same height
outside K, so g lies in B_K(f, eps) and not in the uniform ball. The program checks both facts.
"""

import math

from mhb.figlib import FULL, figure

EPS = 0.5
A = 5.0
K = (-2.0, 2.0)


def f(x):
    return 0.6 * math.sin(0.8 * x)


def g(x):
    return f(x) + 0.3 * math.sin(2 * x) + 0.15 * max(0.0, abs(x) - 2) ** 2


GRID = [-A + 2 * A * k / 400 for k in range(401)]
assert all(abs(g(x) - f(x)) < EPS for x in GRID if K[0] <= x <= K[1])
assert abs(g(A) - f(A)) > EPS and abs(g(-A) - f(-A)) > EPS
ALT = ("Axes with the graph of a wave f. A shaded band around f is drawn only over the interval K from -2 to 2, "
       "marked on the x-axis. A dashed graph g stays inside the band over K and moves far from f outside K.")


@figure("g1-fsp-compact", size=(FULL * 0.7, 1.9), aspect="auto", alt=ALT)
def compact(c):
    c.axes(-A, A + 0.3, -1.4, 1.9, xticks=(), yticks=(), zero="")
    band = [x for x in GRID if K[0] <= x <= K[1]]
    up = [(x, f(x) + EPS) for x in band]
    lo = [(x, f(x) - EPS) for x in reversed(band)]
    c.region(up + lo, color="accent", k=0.85, edge="accent", width=0.5)
    c.segment((K[0], 0), (K[1], 0), color="accent", width=2.0)
    c.label((K[0], 0), "-2", pos="below left", size="scriptsize", halo=True)
    c.label((K[1], 0), "2", pos="below right", size="scriptsize")
    c.label((1.2, 0), "K", pos="above", size="scriptsize", color="accent")
    c.function(f, -A, A, color="ink", width=1.1)
    c.function(g, -A, A, ymax=1.85, color="muted", width=1.0, dash="dashed")
    c.label((A, f(A)), "f", pos="right", size="scriptsize")
    c.label((-4.6, g(-4.6)), "g", pos="right", size="scriptsize", color="muted")
    c.view(-A - 0.4, A + 1.0, -1.5, 2.1)
