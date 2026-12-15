"""A3, Chapter 1, fig:grp-roots-of-unity. The sixth roots of unity, the powers of zeta = cos 60 + i sin 60 degrees.

The six numbers zeta^k, k = 0 to 5, lie on the unit circle at the angles 60k degrees and form a regular hexagon. Each
multiplication by zeta turns the plane by 60 degrees, so it moves each root to the next one (the arrows), and
zeta^6 = 1. The program computes the powers with complex numbers and checks that zeta^6 = 1 and zeta^3 = -1.
"""

import cmath
import math

from mhb.figlib import figure

ZETA = cmath.exp(2j * math.pi / 6)
POW = [ZETA ** k for k in range(7)]
assert abs(POW[6] - 1) < 1e-12 and abs(POW[3] + 1) < 1e-12
NAMES = ["1", r"\zeta", r"\zeta^2", r"\zeta^3 = -1", r"\zeta^4", r"\zeta^5"]
POS = ["right", "above right", "above left", "left", "below left", "below right"]

ALT = ("The unit circle with six dots at the angles 0, 60, 120, 180, 240 and 300 degrees, labelled 1, zeta, zeta "
       "squared, zeta cubed equal to minus 1, zeta to the 4 and zeta to the 5. Dashed segments join them into a "
       "regular hexagon, and short curved arrows outside the circle lead from each dot to the next one "
       "counterclockwise.")


@figure("a3-grp-roots-of-unity", size=(2.6, 2.4), alt=ALT)
def roots(c):
    c.segment((-1.5, 0), (1.5, 0), color="light", width=0.5)
    c.segment((0, -1.35), (0, 1.35), color="light", width=0.5)
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    pts = [(z.real, z.imag) for z in POW[:6]]
    c.path(pts, closed=True, color="series1", width=0.6, dash="dashed")
    for k in range(6):
        c.arc((0, 0), 1.16, 60 * k + 10, 60 * k + 50, color="series2", width=0.7, arrow="->")
        c.point(pts[k], color="series1", r=2.0)
        c.label(pts[k], NAMES[k], pos=POS[k], size="footnotesize")
