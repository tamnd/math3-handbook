"""N4, Chapter 2, fig:lsys-spirals. A stable focus and a center.

(a) A = [[-1, -4], [1, -1]], eigenvalues -1 +- 2i: the orbits that enter [-2, 2]^2 through its edge wind
counterclockwise into 0. (b) A = [[0, 1], [-4, 0]], eigenvalues +-2i: the orbits from (s, 0), s = 0.24, 0.48, 0.72, 0.96,
are the ellipses 4 x1^2 + x2^2 = 4 s^2, run clockwise with the period pi. The program checks the eigenvalues, that
e^{pi A} = I for the center, that 4 x1^2 + x2^2 is constant along the orbits, and the direction of rotation from
the sign of the angular speed.
"""

import math

import numpy as np
from n4kit import expm, frame, linear_orbit, portrait

from mhb.figlib import WIDE, figure

BOX = (-2.0, 2.0, -2.0, 2.0)
F = np.array([[-1.0, -4.0], [1.0, -1.0]])
C = np.array([[0.0, 1.0], [-4.0, 0.0]])
assert np.allclose(sorted(np.linalg.eigvals(F).imag), [-2, 2]) and np.allclose(np.linalg.eigvals(F).real, -1)
assert np.allclose(expm(C, math.pi), np.eye(2), atol=1e-9)
RINGS = [linear_orbit(C, (s, 0.0), 0.0, math.pi, 400) for s in (0.24, 0.48, 0.72, 0.96)]
for r in RINGS:
    q = 4 * r[:, 0] ** 2 + r[:, 1] ** 2
    assert np.ptp(q) < 1e-9 * q[0]
# angular speed x1 x2' - x2 x1' at (1, 0) is a21: positive (counterclockwise) for F, negative for C
assert F[1, 0] > 0 and C[1, 0] < 0

ALT = ("Two square panels. Left: spirals that wind counterclockwise into the origin. Right: four nested ellipses "
       "around the origin, taller than wide, with arrows showing clockwise motion.")
H_IN = 2.1


@figure("n4-lsys-spirals", size=(WIDE, H_IN), panels=2, alt=ALT)
def spirals(a, b):
    frame(a, *BOX)
    a.caption = "stable focus"
    portrait(a, F, BOX, starts=[(2.0, s) for s in (-1.0, 1.0)] + [(-2.0, s) for s in (-1.0, 1.0)], t1=8.0,
             n=800, at=0.1)
    a.point((0, 0), color="ink", r=2.0)
    frame(b, *BOX)
    b.caption = "center"
    for k, r in enumerate(RINGS):
        portrait(b, C, BOX, starts=[tuple(r[0])], t1=math.pi, n=400, at=0.12 + 0.1 * k)
    b.point((0, 0), color="ink", r=2.0)
