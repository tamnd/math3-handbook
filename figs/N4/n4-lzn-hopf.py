"""N4, Chapter 9, fig:lzn-hopf. A Hopf bifurcation.

x' = m x - y - x r^2, y' = x + m y - y r^2, that is r' = r(m - r^2), theta' = 1. The linearization at the origin has
the eigenvalues m +- i. For m = -0.2 and m = 0 the origin attracts every orbit (for m = 0 slowly, like r ~ 1/sqrt(2t));
for m = 0.2 it repels, and the orbits from inside and outside wind onto the periodic orbit r = sqrt(m) (accent). The
program checks the eigenvalues and that both orbits for m = 0.2 end near the circle.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import FULL, figure, style

BOX = (-0.8, 0.8, -0.8, 0.8)
MS = [-0.2, 0.0, 0.2]


def field(m):
    def f(t, z):
        x, y = z
        r2 = x * x + y * y
        return [m * x - y - x * r2, x + m * y - y * r2]
    return f


for m in MS:
    assert np.allclose(sorted(np.linalg.eigvals([[m, -1], [1, m]]), key=lambda z: z.imag), [m - 1j, m + 1j])
STARTS = {-0.2: [(0.78, 0.0)], 0.0: [(0.78, 0.0)], 0.2: [(0.78, 0.0), (0.05, 0.0)]}
ORB = {m: [rk4(field(m), np.array(p), 0.0, 60.0, 9000)[1] for p in STARTS[m]] for m in MS}
for o in ORB[0.2]:
    assert abs(math.hypot(*o[-1]) - math.sqrt(0.2)) < 1e-4
ORB[0.2] = [ORB[0.2][0][:1100], ORB[0.2][1][:1900]]
assert math.hypot(*ORB[-0.2][0][-1]) < 1e-4
assert abs(math.hypot(*ORB[0.0][0][-1]) - 0.78 / math.sqrt(1 + 2 * 0.78 ** 2 * 60)) < 1e-5

ALT = ("Three square panels. Left: a spiral that winds quickly into the origin. Middle: a spiral that winds into the "
       "origin more slowly, with many turns. Right: an accent circle about the origin, a spiral from outside winding "
       "onto it, and a spiral from near the origin, an open circle, winding out onto it.")
H_IN = 2.0


@figure("n4-lzn-hopf", size=(FULL, H_IN), panels=3, share=False, alt=ALT)
def hopf(a, b, c):
    for p, m in zip((a, b, c), MS, strict=True):
        frame(p, *BOX)
        for o in ORB[m]:
            draw_orbit(p, o, BOX, at=0.03 if m <= 0 else 0.2, width=style.VECTOR)
        if m > 0:
            r = math.sqrt(m)
            p.path([(r * math.cos(s), r * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 361)], color="accent",
                   width=style.CTRL)
        p.point((0.0, 0.0), hollow=m > 0, r=2.0)
        p.caption = rf"$\mu = {m:g}$"
