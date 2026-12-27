"""N24, Chapter 3, fig:hske-ellipse. The ellipses (w + 1/w)/2 with |w| = 1.5, 2 and 1 + sqrt(2).

They have the foci -1 and 1. The program checks the half axes: their sum is rho, and the vertical one is 1 for
rho = 1 + sqrt(2), so that the points i and -i are on the largest ellipse.
"""

import cmath
import math

from mhb.figlib import FULL, figure

RHO = (1.5, 2.0, 1 + math.sqrt(2))


def ellipse(r, n=160):
    pts = []
    for i in range(n + 1):
        w = r * cmath.exp(2j * math.pi * i / n)
        z = (w + 1 / w) / 2
        pts.append((z.real, z.imag))
    return pts


for _r in RHO:
    _a, _b = (_r + 1 / _r) / 2, (_r - 1 / _r) / 2
    assert abs(_a + _b - _r) < 1e-12 and abs(_a ** 2 - _b ** 2 - 1) < 1e-12
    assert all(abs(math.hypot(x - 1, y) + math.hypot(x + 1, y) - 2 * _a) < 1e-12 for x, y in ellipse(_r))
assert abs((RHO[2] - 1 / RHO[2]) / 2 - 1) < 1e-12

ALT = ("Three ellipses, one inside the other, with the center 0. A thick segment on the real axis joins their common foci "
       "-1 and 1. The smallest ellipse is flat and passes close to the foci. The largest one passes through the points i "
       "and -i, which have small open circles, and meets the real axis near -1.41 and 1.41.")


@figure("n24-hske-ellipse", size=(FULL * 0.72, 2.7), alt=ALT)
def ellipses(c):
    c.segment((-1.95, 0), (1.95, 0), color="muted", width=0.5)
    c.segment((0, -1.25), (0, 1.25), color="muted", width=0.5)
    for i, r in enumerate(RHO):
        c.curve(ellipse(r), color=f"series{i + 1}", width=1.2)
    c.segment((-1, 0), (1, 0), color="ink", width=1.8)
    c.point((-1, 0), "-1", pos="below right", r=1.8)
    c.point((1, 0), "1", pos="below left", r=1.8)
    c.point((0, 1), "i", pos="above right", hollow=True, r=2.0)
    c.point((0, -1), "-i", pos="below right", hollow=True, r=2.0)

    def at(r, t):
        return ((r + 1 / r) / 2 * math.cos(t), (r - 1 / r) / 2 * math.sin(t))
    c.label(at(RHO[0], 1.95), r"\rho = 1.5", pos="below", size="scriptsize", color="series1", gap=3)
    c.label(at(RHO[1], 1.95), r"\rho = 2", pos="below", size="scriptsize", color="series2", gap=3)
    c.label(at(RHO[2], 0.75), r"\rho = 1 + \sqrt2", pos="above right", size="scriptsize", color="series3", gap=2)
