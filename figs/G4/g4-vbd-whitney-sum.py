"""G4, Chapter 6, fig:vbd-whitney-sum.

Two panels. (a) The unit sphere with six points p, at each a tangent vector v (blue) and the normal vector cp (orange),
a vector of the fibre of the trivial line bundle at p. (b) The sums v + cp drawn from the origin (ink), inside a faint
unit sphere; the map (v, c) -> v + cp is the isomorphism TS^2 + eps^1 = S^2 x R^3 of @eq:vbd-ts2-sum.

The program checks that each v is tangent (v . p = 0) and that (v, c) is recovered from w = v + cp as
c = w . p and v = w - (w . p) p.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, tangent_frame
from mhb.figlib import FULL, figure

DATA = []
for k, (u, lat, a, l, c) in enumerate([(0.2, 0.5, 0.3, 0.45, 0.6), (4.2, 0.95, 2.0, 0.4, 0.8),
                                        (6.0, -0.5, 4.1, 0.4, 0.7), (3.9, 0.1, 1.0, 0.45, 0.9),
                                        (4.7, -0.7, 3.0, 0.4, 0.8), (5.6, 0.3, 5.2, 0.45, 0.5)]):
    p = sphere(u, lat)
    e1, e2 = tangent_frame(p)
    v = l * (math.cos(a) * e1 + math.sin(a) * e2)
    assert abs(v @ p) < 1e-12
    w = v + c * p
    assert abs(w @ p - c) < 1e-12 and np.allclose(w - (w @ p) * p, v)
    DATA.append((p, v, c, w))
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels, each with a sphere. On the left, six dots on the sphere, each with a blue arrow along the surface "
       "and an orange arrow pointing straight out of the sphere. On the right, a faint sphere with six black "
       "arrows that start at its centre.")


@figure("g4-vbd-whitney-sum", size=(FULL, 2.3), panels=2, view=(-60, 25), share=False, alt=ALT)
def whitney(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.4, 0.9))
    for p, v, c, _ in DATA:
        s.arrow(p * 1.01, p * 1.01 + v, color="series1", width=0.8, bias=0.2)
        s.arrow(p * 1.01, p * (1.01 + c), color="series2", width=0.8, bias=0.2)
    s.draw()
    s = Scene(a)
    for p, *_ in DATA:
        s.dot(p * 1.01, r=0.04)
    s.draw()
    a.label((0, 0, -1.05), "S^2", pos="below")
    s = Scene(b)
    s.surface(S, color="muted", edge="muted", width=0.04, k=(0.8, 0.94), opacity=0.35)
    for p, v, c, w in DATA:
        s.arrow(np.zeros(3), w, color="ink", width=0.8, bias=0.3)
    s.draw()
    b.label((0, 0, -1.05), "\\mathbb{R}^3", pos="below")
