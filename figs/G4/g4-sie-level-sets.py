"""G4, Chapter 3, fig:sie-level-sets.

Three panels with the level sets of g(x, y, z) = x^2 + y^2 - z^2 in R^3. (a) g = 1, the hyperboloid of one sheet
(cosh s cos u, cosh s sin u, sinh s). (b) g = -1, the hyperboloid of two sheets (sinh s cos u, sinh s sin u,
+-cosh s). (c) g = 0, the double cone (s cos u, s sin u, s), with its vertex marked. The values 1 and -1 are regular
values of g; the value 0 is not, since the gradient (2x, 2y, -2z) vanishes at the origin.

The program checks that g takes the value 1, -1 or 0 on each grid, and that the gradient vanishes on the cone only at
the vertex.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def g(p):
    return p[0] ** 2 + p[1] ** 2 - p[2] ** 2


def one(u, s):
    return np.array([math.cosh(s) * math.cos(u), math.cosh(s) * math.sin(u), math.sinh(s)])


def two(sign):
    return lambda u, s: np.array([math.sinh(s) * math.cos(u), math.sinh(s) * math.sin(u), sign * math.cosh(s)])


def cone(u, s):
    return np.array([s * math.cos(u), s * math.sin(u), s])


H1 = grid(one, 0, 2 * math.pi, -1.2, 1.2, 32, 12)
H2 = [grid(two(1), 0, 2 * math.pi, 0, 1.25, 32, 8), grid(two(-1), 0, 2 * math.pi, 0, 1.25, 32, 8)]
C = [grid(cone, 0, 2 * math.pi, 0, 1.6, 32, 8), grid(cone, 0, 2 * math.pi, -1.6, 0, 32, 8)]
for P, c in ((H1, 1), (H2[0], -1), (H2[1], -1), (C[0], 0), (C[1], 0)):
    assert np.allclose([g(p) for p in P.reshape(-1, 3)], c, atol=1e-9)
for p in C[0].reshape(-1, 3):
    assert (np.linalg.norm(p) < 1e-12) == (np.linalg.norm(2 * p) < 1e-12)

ALT = ("Three panels of surfaces. On the left, a hyperboloid of one sheet, a waisted tube. In the middle, a "
       "hyperboloid of two sheets, two bowls opening up and down with a gap between them. On the right, a double "
       "cone with its vertex marked by a dot.")


@figure("g4-sie-level-sets", size=(FULL, 2.2), panels=3, view=(-55, 18), share=True, alt=ALT)
def level_sets(a, b, c):
    s = Scene(a)
    s.surface(H1, color="series1", edge="series1", width=0.08, opacity=0.85)
    s.draw()
    s = Scene(b)
    for P in H2:
        s.surface(P, color="series1", edge="series1", width=0.08, opacity=0.85)
    s.draw()
    s = Scene(c)
    for P in C:
        s.surface(P, color="series2", edge="series2", width=0.08, opacity=0.85)
    s.dot(np.zeros(3), r=0.07, bias=0.5)
    s.draw()
    a.label((0, 0, -2.35), "g = 1", pos="below", size="footnotesize")
    b.label((0, 0, -2.45), "g = -1", pos="below", size="footnotesize")
    c.label((0, 0, -2.25), "g = 0", pos="below", size="footnotesize")
