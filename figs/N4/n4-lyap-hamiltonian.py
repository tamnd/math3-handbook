"""N4, Chapter 10, fig:lyap-hamiltonian. Orbits of a Hamiltonian system lie on the level curves of H.

H = x2^2/2 + x1^4/4 - x1^2/2, with x1' = x2, x2' = x1 - x1^3. The minima (+-1, 0) of H are centers, and the saddle
(0, 0) lies on the figure eight H = 0 (accent, the two orbits that tend to the saddle in both directions). The closed
orbits are computed from (x0, 0) with H = -0.2, -0.1 (inside the wells) and 0.15, 0.6 (around both), and run
clockwise around the minima. The program checks that H stays constant along the computed orbits and that each orbit
closes.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import WIDE, figure, style

BOX = (-2.0, 2.0, -1.4, 1.4)


def H(x):
    return x[..., 1] ** 2 / 2 + x[..., 0] ** 4 / 4 - x[..., 0] ** 2 / 2


def field(t, x):
    return [x[1], x[0] - x[0] ** 3]


def start(c):
    """The largest x0 > 0 with H(x0, 0) = c: x0^2 = 1 + sqrt(1 + 4 c)."""
    return math.sqrt(1 + math.sqrt(1 + 4 * c))


ORB = []
for c in (-0.2, -0.1, 0.15, 0.6):
    for sign in ((1, -1) if c < 0 else (1,)):
        p = np.array([sign * start(c), 0.0])
        assert abs(H(p) - c) < 1e-12
        xs = rk4(field, p, 0.0, 14.0, 7000)[1]
        assert np.max(np.abs(H(xs) - c)) < 1e-8
        # the orbit comes back to its start
        assert min(math.dist(q, p) for q in xs[1000:]) < 1e-2
        ORB.append(xs)
U = np.linspace(-math.sqrt(2), math.sqrt(2), 401)
EIGHT_Y = np.sqrt(np.maximum(0.0, U ** 2 - U ** 4 / 2))
EIGHT = [(list(zip(U[U >= 0], EIGHT_Y[U >= 0])) + list(zip(U[U >= 0][::-1], -EIGHT_Y[U >= 0][::-1]))),
         (list(zip(U[U <= 0], EIGHT_Y[U <= 0])) + list(zip(U[U <= 0][::-1], -EIGHT_Y[U <= 0][::-1])))]
assert all(np.max(np.abs(H(np.array(e)))) < 1e-12 for e in EIGHT)

ALT = ("A wide picture of the plane. Closed curves: two small ovals about each of the points (-1, 0) and (1, 0), a "
       "figure eight through the origin in the accent colour, and two larger closed curves around it. Arrows show "
       "clockwise motion around the points (-1, 0) and (1, 0).")
H_IN = 2.1


@figure("n4-lyap-hamiltonian", size=(WIDE, H_IN), alt=ALT)
def hamiltonian(c):
    frame(c, *BOX)
    for e in EIGHT:
        c.path(e, color="accent", width=style.CTRL, closed=True)
    for o in ORB:
        draw_orbit(c, o[::8], BOX, at=0.12, width=style.VECTOR)   # every 8th of the 7001 checked points
    c.point((-1.0, 0.0), r=2.0)
    c.point((1.0, 0.0), r=2.0)
    c.point((0.0, 0.0), hollow=True, r=2.0)
