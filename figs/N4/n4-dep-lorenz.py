"""N4, Chapter 4, fig:dep-lorenz. The Lorenz attractor seen in the (x, z) plane.

The solution starts at the point xi of n4kit.lorenz_start, near the attractor, and runs for 0 <= t <= 40 by rk4
with h = 0.002. The figure draws (x(t), z(t)) at every second step, and the three equilibria: the origin and
C+- = (+-sqrt(72), +-sqrt(72), 27). The program checks that C+- are zeros of the field, and that the solution
(at every step) stays in the box |x| < 20, 0 < z < 50 and visits both halves x > 0 and x < 0 many times.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style
from n4kit import lorenz, lorenz_start, rk4

Q = math.sqrt(72)
for s in (1, -1):
    assert np.max(np.abs(lorenz(0, [s * Q, s * Q, 27]))) < 1e-12
TS, XS = rk4(lorenz, lorenz_start(), 0.0, 40.0, 20000)
assert np.max(np.abs(XS[:, 0])) < 20 and 0 < np.min(XS[:, 2]) and np.max(XS[:, 2]) < 50
SWITCH = int(np.sum(np.sign(XS[1:, 0]) != np.sign(XS[:-1, 0])))
assert SWITCH > 15, SWITCH

ALT = ("A curve that winds around two points, one on each side, at the height 27, like the two wings of a "
       "butterfly. It makes several loops around one point, then crosses over and loops around the other. The "
       "origin at the bottom is marked with an open circle.")
H_IN = 2.6


@figure("n4-dep-lorenz", size=(HALF, H_IN), aspect="auto", alt=ALT)
def lorenz_fig(c):
    c.view(-23, 24, -4, 53)
    c.axes(-20, 20, 0, 48, xlabel="x", ylabel="z", xticks=[-10, 10], yticks=[10, 20, 30, 40], zero="", halo=True)
    pts = [(float(x), float(z)) for x, z in zip(XS[::2, 0], XS[::2, 2])]   # every 2nd of the checked points
    for k in range(0, len(pts) - 1, 1000):
        c.path(pts[k:k + 1001], color="ink", width=0.3)
    for s in (1, -1):
        c.point((s * Q, 27), r=2.0, color="accent")
    c.label((Q, 27), r"C_+", pos="right", color="accent", size="footnotesize", halo=True, gap=5)
    c.label((-Q, 27), r"C_-", pos="left", color="accent", size="footnotesize", halo=True, gap=5)
    c.point((0, 0), hollow=True, r=2.0)
