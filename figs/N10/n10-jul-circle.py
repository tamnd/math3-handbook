"""N10, Chapter 13, fig:jul-circle. The squaring map z -> z^2.

Orbits of z -> z^2, joined by straight segments: from 0.93 e^{6 pi i/7} the moduli 0.93^(2^n) shrink to 0 while
the angles run through 3/7, 6/7, 5/7 of a turn, and from 1.04 e^{0.05i} the moduli grow to infinity while the angles
double (the points of modulus below 2 are drawn). On the unit circle the map doubles the angle: the accent
triangle joins the cycle e^{2 pi i/7} -> e^{4 pi i/7} -> e^{8 pi i/7}, of angles 1/7, 2/7, 4/7 of a turn (checked).
"""

import cmath
import math

from julkit import orbit

from mhb.figlib import FULL, figure, style

INSIDE = orbit(0, 0.93 * cmath.exp(6j * math.pi / 7), 6)
OUTSIDE = orbit(0, 1.04 * cmath.exp(0.05j), 5)
assert abs(INSIDE[-1]) < 0.1 and abs(OUTSIDE[-1]) > 3
CYCLE = [cmath.exp(2j * math.pi * k / 7) for k in (1, 2, 4)]
assert abs(CYCLE[2] ** 2 - CYCLE[0]) < 1e-12

ALT = ("The unit circle in accent. A path of dots joined by straight lines starts just inside the circle on the left "
       "and jumps in ever shorter distances from the origin until it ends there; another starts just outside on the "
       "right and runs off upwards. An accent triangle joins three points of the circle.")


def pts(zs):
    return [(z.real, z.imag) for z in zs]


@figure("n10-jul-circle", size=(FULL, 2.4), aspect="equal", alt=ALT)
def circle(c):
    c.view(-1.5, 2.6, -1.25, 1.45)
    c.line((-1.5, 0), (2.6, 0), color="muted", width=style.AXIS)
    c.line((0, -1.25), (0, 1.45), color="muted", width=style.AXIS)
    c.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    c.path(pts(CYCLE), color="accent", width=style.CTRL, closed=True)
    for z, s in zip(CYCLE, ("1/7", "2/7", "4/7")):
        c.point((z.real, z.imag), color="accent")
        c.label((z.real, z.imag), s, size="footnotesize",
                pos="above right" if z.real > 0 else "above left" if z.imag > 0 else "below left")
    for orb in (INSIDE, OUTSIDE):
        o = [z for z in orb if abs(z) < 2]
        c.path(pts(o), color="ink", width=style.CTRL)
        for z in o:
            c.point((z.real, z.imag), r=1.3)
    c.point((0, 0), "0", pos="above right", hollow=True)
