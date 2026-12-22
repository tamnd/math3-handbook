"""C8, Chapter 10, fig:larn-level-set. A level set of two oscillators as a torus in space.

For nu_1 = nu_2 = 1 the set F1 = F2 = 1/4 is |z1|^2 = |z2|^2 = 1/2 with z_j = q_j + i p_j, inside the unit sphere of
R^4. The stereographic projection from (z1, z2) = (0, i) carries it to the torus of revolution with the radii sqrt 2
and 1. The program asserts this, and that the motion with the frequencies 1 and 2 closes after 2 pi.
"""

import math

import numpy as np
from larnkit import Torus, circle_profile

from mhb.figlib import figure, style

W = 1 / math.sqrt(2)


def space(a, b):
    """The image of the point with the angles a, b: q_j = W sin, p_j = W cos, so that both grow with the time."""
    q1, p1, q2, p2 = W * math.sin(a), W * math.cos(a), W * math.sin(b), W * math.cos(b)
    assert abs(q1 * q1 + p1 * p1 - 0.5) < 1e-12 and abs(q1 * q1 + p1 * p1 + q2 * q2 + p2 * p2 - 1) < 1e-12
    return np.array([q1, p1, q2]) / (1 - p2)


for a in np.linspace(0, 6, 13):
    for b in np.linspace(0, 6, 13):
        x, y, z = space(a, b)
        assert abs((math.hypot(x, y) - math.sqrt(2)) ** 2 + z * z - 1) < 1e-12
assert np.allclose(space(0.3 + 2 * math.pi, 0.5 + 4 * math.pi), space(0.3, 0.5))
T = Torus(circle_profile(math.sqrt(2), 1.0), el=48)
TS = np.linspace(0, 2 * math.pi, 721)
A0, B0 = 2.75, 0.75

ALT = ("A torus seen obliquely from above, twice. Left: a circle along the long way around the torus and a circle "
       "around the tube meet at one point. Right: one closed curve on the torus that goes once around the long way "
       "and twice around the tube; the parts behind the surface are dashed.")


@figure("c8-larn-level-set", size=(5.2, 2.3), panels=2, share=False, alt=ALT)
def level(a, b):
    for c in (a, b):
        c.view(-2.65, 2.65, -2.15, 2.15)
        T.mesh(c)
        T.outline(c)
    T.draw(a, [space(A0 + s, B0) for s in TS], color="series1")
    T.draw(a, [space(A0, B0 + s) for s in TS], color="series2")
    p = space(A0, B0)
    assert T.visible(p)
    a.point(T.view(p), color="ink", r=2.0)
    T.draw(b, [space(A0 + s, B0 + 2 * s) for s in TS], color="series1")
