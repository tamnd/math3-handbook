"""G5, Chapter 4, fig:covr-torus-plane. The plane over the torus, with the lift of a loop of class (2, 1).

The path is g(t) = (2 t, t + 0.18 sin 2 pi t) for t in [0, 1], from (0, 0) to (2, 1) in the plane; its image under
q(x, y) = (p(x), p(y)) is a loop in the torus. (a) The plane with the squares of side 1 and the lattice points, and
the path g. (b) The square [0, 1]^2 of the torus, with the sides glued as in fig:fgrp-torus-loops, and the loop
drawn as the points g(t) mod 1. The program checks that g starts and ends at lattice points, that for 0 < t < 1 the
path meets no horizontal line of the grid and meets the vertical lines only once, at x = 1 for t = 1/2, so the square
cuts the loop into the two pieces g([0, 1/2]) and g([1/2, 1]) - (1, 0).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def g(t):
    return np.array([2 * t, t + 0.18 * math.sin(2 * math.pi * t)])


T = np.linspace(0, 1, 401)
G = np.array([g(t) for t in T])
assert np.allclose(G[0], (0, 0)) and np.allclose(G[-1], (2, 1))
inner = G[1:-1]
assert np.all((inner[:, 1] > 0) & (inner[:, 1] < 1))
cross = [i for i in range(1, len(T) - 1) if math.floor(G[i - 1][0]) != math.floor(G[i][0])]
assert len(cross) == 1 and abs(T[cross[0]] - 0.5) < 0.01
FIRST = np.array([g(t) for t in np.linspace(0, 0.5, 201)])
SECOND = np.array([g(t) - np.array([1, 0]) for t in np.linspace(0.5, 1, 201)])
for piece in (FIRST, SECOND):
    assert np.all((piece >= -1e-12) & (piece <= 1 + 1e-12))

ALT = ("Two panels. In the first, a grid of unit squares with dots at the integer points, and a thick wavy path "
       "from the point (0, 0) to the point (2, 1). In the second, a square with arrows a on the bottom and top and b "
       "on the sides; the same path, cut at the right side of the square, makes two thick pieces, one from the lower "
       "left corner to the middle of the right side and one from the middle of the left side to the upper right corner.")


def square(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    for p, q, lab, pos in (((0, 0), (1, 0), "a", "below"), ((0, 1), (1, 1), "a", "above"),
                           ((0, 0), (0, 1), "b", "left"), ((1, 0), (1, 1), "b", "right")):
        p, q = np.array(p, float), np.array(q, float)
        c.segment(p, q, color="ink", width=0.7)
        c.arrow(p + 0.45 * (q - p), p + 0.6 * (q - p), width=0.8)
        c.label((p + q) / 2, lab, pos=pos, size="footnotesize")


@figure("g5-covr-torus-plane", size=(FULL * 0.85, 2.0), panels=2, ratios=(1.9, 1.0), share=False, alt=ALT)
def plot(a, b):
    a.grid(-1, 3, -1, 2, step=1.0, color="light")
    for x in range(-1, 4):
        for y in range(-1, 3):
            a.point((x, y), r=1.2, color="muted")
    a.path(G, color="accent", width=1.6)
    a.point((0, 0), "(0, 0)", pos="below left", r=1.7, size="footnotesize")
    a.point((2, 1), "(2, 1)", pos="above right", r=1.7, size="footnotesize")
    a.label((-1, 2), r"\mathbb{R}^2", pos="above left", size="footnotesize")
    square(b)
    b.path(FIRST, color="accent", width=1.6)
    b.path(SECOND, color="accent", width=1.6)
    b.point((0, 0), r=1.5)
    b.point((1, 0.5), r=1.2, color="accent")
    b.point((0, 0.5), r=1.2, color="accent")
    b.point((1, 1), r=1.5)
    b.label((1, 1), "T^2", pos="above right", size="footnotesize")
