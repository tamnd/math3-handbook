"""N7, Chapter 3, fig:bop-kernel. The level curves of the kernel min(x, y) - xy of the operator K.

Below the diagonal the kernel is y(1 - x), above it x(1 - y). So the level curve for c is made of the arc
y = c/(1 - x) below the diagonal and the arc y = 1 - c/x above it. Both arcs join the points (a, a) and (b, b) of the
diagonal, where a < 1/2 < b are the roots of t(1 - t) = c. The program checks that the plotted points lie on the level
c, and that the largest value of the kernel on a grid is 1/4, at (1/2, 1/2), and its square integral is 1/90.
"""

import math

from mhb.figlib import figure

LEVELS = [0.02, 0.06, 0.10, 0.14, 0.18, 0.22]


def kernel(x, y):
    return min(x, y) - x * y


def ends(c):
    r = math.sqrt(1 - 4 * c)
    return (1 - r) / 2, (1 + r) / 2


def level(c, n=120):
    a, b = ends(c)
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    lower = [(x, c / (1 - x)) for x in xs]
    upper = [(x, 1 - c / x) for x in reversed(xs)]
    return lower + upper[1:]


for c in LEVELS:
    assert all(abs(kernel(x, y) - c) < 1e-12 for x, y in level(c))
G = [i / 200 for i in range(201)]
assert max(kernel(x, y) for x in G for y in G) == kernel(0.5, 0.5) == 0.25
M = 400
SQ = sum(kernel((i + 0.5) / M, (j + 0.5) / M) ** 2 for i in range(M) for j in range(M)) / M ** 2
assert abs(SQ - 1 / 90) < 1e-5

ALT = ("The unit square with its diagonal from (0, 0) to (1, 1) dashed. Six closed curves are nested around the "
       "centre (1/2, 1/2). Each curve has two corners on the diagonal and is made of two arcs, one below the diagonal "
       "and one above it, mirror images of each other in the diagonal. The outer curve, for c = 0.02, runs close to "
       "the edges, and the inner one, for c = 0.22, is a small lens around the centre, marked with a dot.")


@figure("n7-bop-kernel", size=(2.7, 2.7), aspect="equal", alt=ALT)
def kernel_levels(c):
    c.view(-0.12, 1.12, -0.12, 1.12)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6)
    c.segment((0, 0), (1, 1), color="muted", width=0.5, dash="dashed")
    for i, lev in enumerate(LEVELS):
        c.path(level(lev), color="accent", width=0.6 + 0.12 * i, closed=True)
    c.point((0.5, 0.5), r=1.5, color="accent")
    c.label((0.5, 0.02 / 0.5), "0.02", pos="above", size="scriptsize", color="accent", gap=1.5)
    c.label((0, 0), "0", pos="below left", size="scriptsize", gap=1.5)
    c.label((1, 0), "1", pos="below", size="scriptsize", gap=1.5)
    c.label((0, 1), "1", pos="left", size="scriptsize", gap=1.5)
    c.label((0.5, -0.02), "x", pos="below", size="footnotesize", gap=2)
    c.label((-0.02, 0.5), "y", pos="left", size="footnotesize", gap=2)
