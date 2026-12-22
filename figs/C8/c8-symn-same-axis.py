"""C8, Chapter 5, fig:symn-same-axis. Four Kepler orbits of the energy -0.28 for m = k = 1.

They start at the distances 25/14, 1.3, 1 and 0.5 on the positive x axis, with a velocity orthogonal to it. The
program asserts the eccentricities 0, 0.272, 0.44, 0.72 and, by integration, that each closes after 14.993321.
"""

import math

import numpy as np
from symnkit import A, PERIOD, circle, kepler, points, rk4

from mhb.figlib import figure, style

ORB = []
for r, e in ((25 / 14, 0.0), (1.3, 0.272), (1.0, 0.44), (0.5, 0.72)):
    v = math.sqrt(2 * (1 / r - 0.28))
    S = rk4(kepler, (r, 0, 0, v), PERIOD, 8000)
    assert abs(1 - r / A - e) < 1e-12 and np.max(np.abs(S[-1] - S[0])) < 1e-6
    assert abs(S[:, 0].max() - S[:, 0].min() - 2 * A) < 1e-6
    ORB.append((S[::20, :2], e))

ALT = ("Four closed curves around one point: a circle and three ellipses that are longer to the left. All have the same "
       "length from left to right. The narrowest passes close to the point.")


@figure("c8-symn-same-axis", size=(4.6, 3.1), alt=ALT)
def axis(c):
    c.view(-3.4, 2.6, -2.05, 2.05)
    for i, (P, e) in enumerate(ORB):
        c.path(points(P), color=f"series{i + 1}", width=style.CURVE)
    c.point((0, 0), color="ink", r=2.6)
    c.label((1.27, 1.27), "e = 0", pos="above right", color="series1", gap=4)
    c.label((-2.6, 0.84), "e = 0.72", pos="above left", color="series4", gap=4)
