"""G1, Chapter 3, fig:spq-torus. The torus in two steps.

(a) Gluing the edges a of the square (t = 0 with t = 1) rolls it into the tube C(s, t) = (L s, r cos v, r sin v) with
v = 2 pi t + pi / 2; the seam a runs along the top. The ends s = 0 and s = 1 are the circles b. (b) Gluing the two end
circles bends the tube into the torus F(2 pi s, v) of fig:spq-opening; the seam becomes the top circle and the two
ends become one circle b. The program checks that C is constant exactly on the classes of the first gluing, on a grid.
"""

import math

import numpy as np
from spqkit import surface, torus, torus_inside

from mhb.figlib import FULL, figure

R, r, L = 1.0, 0.42, 2.6
F = torus(R, r)


def C(s, t):
    v = 2 * math.pi * t + math.pi / 2
    return np.array([L * (s - 0.5), r * math.cos(v), r * math.sin(v)])


N = 16
grid = [(i / N, j / N) for i in range(N + 1) for j in range(N + 1)]
for s, t in grid:
    for s2, t2 in grid:
        assert np.allclose(C(s, t), C(s2, t2), atol=1e-9) == (s == s2 and t % 1 == t2 % 1)
ALT = ("Two panels. (a) A shaded horizontal tube; a thick line labelled a runs along its top, and its two end circles "
       "are labelled b. (b) A shaded torus with a thick circle a round the top and one thick circle b round the tube.")


def cyl(s, v):
    return C(s, (v - math.pi / 2) / (2 * math.pi))


@figure("g1-spq-torus", size=(FULL, 2.0), panels=2, view=(-62, 24), alt=ALT)
def torus_steps(a, b):
    vs = np.linspace(0, 2 * math.pi, 121)
    seam = [C(s, 0) * np.array([1, 1, 1.03]) for s in np.linspace(0, 1, 41)]
    ends = [([cyl(s0, v) for v in vs], {"color": "ink", "width": 1.3}) for s0 in (0.0, 1.0)]
    surface(a, cyl, 0, 1, 0, 2 * math.pi, 16, 24, curves=[(seam, {"color": "accent", "width": 1.4})] + ends)
    a.label(C(0.5, 0), "a", pos="above", color="accent", size="footnotesize", gap=4)
    a.label(C(0, 0.5), "b", pos="below", size="footnotesize", gap=4)
    a.label(C(1, 0.5), "b", pos="below", size="footnotesize", gap=4)
    us = np.linspace(0, 2 * math.pi, 241)
    inside = torus_inside(R)
    ring = [F(u, math.pi / 2) * np.array([1, 1, 1.02]) for u in us]
    tube = [F(0, v) + (F(0, v) - inside(F(0, v))) * 0.03 for v in us]
    surface(b, F, 0, 2 * math.pi, 0, 2 * math.pi, 48, 24, inside=inside,
            curves=[(ring, {"color": "accent", "width": 1.4}), (tube, {"color": "ink", "width": 1.4})])
    b.label(F(math.radians(-62), math.pi / 2), "a", pos="above", color="accent", size="footnotesize", gap=4)
    b.label(F(0, 0), "b", pos="right", size="footnotesize", gap=4)
