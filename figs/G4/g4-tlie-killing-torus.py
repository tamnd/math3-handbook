"""G4, Chapter 7, fig:tlie-killing-torus.

Two panels. (a) The flat torus as the square [0, 2 pi]^2 with opposite sides glued, with arrows of the constant
fields d/du and d/dv, which are Killing fields of du^2 + dv^2. (b) The torus of revolution with the radii a = 2 and
b = 0.75, x(u, v) = ((a + b cos v) cos u, (a + b cos v) sin u, b sin v), with arrows of d/du = x_u, which turns the
torus about the z-axis.

The program checks that x_u = (-(a + b cos v) sin u, (a + b cos v) cos u, 0) = e_z x x(u, v), the velocity field of
the rotation about the z-axis, at 200 points to 1e-6, and that the rotation by any angle maps the torus to itself:
it sends x(u, v) to x(u + s, v).
"""

import math

import numpy as np

from g4kit import Scene, grid, partials, rotation, torus
from mhb.figlib import FULL, figure

A, B = 2.0, 0.75
EZ = np.array([0.0, 0.0, 1.0])
RNG = np.random.default_rng(11)
for u, v in RNG.uniform(0, 2 * math.pi, (200, 2)):
    xu, _ = partials(torus, u, v)
    assert np.linalg.norm(xu - np.cross(EZ, torus(u, v))) < 1e-6
    s = RNG.uniform(0, 2 * math.pi)
    assert np.linalg.norm(rotation(EZ, s) @ torus(u, v) - torus(u + s, v)) < 1e-12
T = grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 48, 24)
ARR = [(u, v) for u in np.linspace(0, 2 * math.pi, 16, endpoint=False) for v in (0.0, math.pi / 2, math.pi,
                                                                                 3 * math.pi / 2)]
ALT = ("Two panels. On the left, a square with a grid of pairs of arrows, one pointing right and one pointing up, "
       "and marks on its sides for the gluing. On the right, a doughnut with arrows that run around it, along four "
       "circles about its vertical axis.")


@figure("g4-tlie-killing-torus", size=(FULL, 2.3), panels=2, view=(-60, 35), share=False, alt=ALT)
def killing_torus(a, b):
    s2 = 2 * math.pi
    a.view(-0.4, s2 + 0.4, -0.4, s2 + 0.4)
    a.path([(0, 0), (s2, 0), (s2, s2), (0, s2)], color="muted", width=0.5, closed=True)
    for p, q in (((0, 0), (s2, 0)), ((0, s2), (s2, s2))):
        a.arrow(p, ((p[0] + q[0]) / 2 + 0.2, p[1]), color="muted", width=0.5)
    for p, q in (((0, 0), (0, s2)), ((s2, 0), (s2, s2))):
        a.arrow(p, (p[0], (p[1] + q[1]) / 2 + 0.2), color="muted", width=0.5)
    for u in np.linspace(0.8, s2 - 0.8, 4):
        for v in np.linspace(0.8, s2 - 0.8, 4):
            a.arrow((u, v), (u + 0.7, v), color="series1", width=0.7)
            a.arrow((u, v), (u, v + 0.7), color="series2", width=0.7)
    a.label((s2, 0), "u", pos="below", size="footnotesize")
    a.label((0, s2), "v", pos="left", size="footnotesize")
    s = Scene(b)
    s.surface(T, color="series4", edge="series4", width=0.04, k=(0.4, 0.9))
    for u, v in ARR:
        p = torus(u, v)
        s.arrow(p, p + 0.2 * np.cross(EZ, p), color="series1", width=0.6)
    s.draw()
