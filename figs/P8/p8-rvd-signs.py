"""P8, Chapter 2, fig:rvd-signs. The two lines orthogonal to u and to v, and the sectors where the signs differ.

The unit vectors u and v have the directions 10 and 60 degrees, so the angle is 50 degrees. The signs of <g, u> and
<g, v> differ for the directions between 100 and 150 degrees and in the opposite sector. The program checks with
directions on a fine grid that the share of the sectors is 50/180, and that the mean of the product of the signs is
(2/pi) arcsin <u, v>, for this angle and for 20 other angles.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, tint

A0, A1 = 10.0, 60.0


def unit(a, r=1.0):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


GRID = (np.arange(720000) + 0.5) / 2000
for al in [A1 - A0] + [9.0 * k for k in range(1, 21)]:
    prod = np.sign(np.cos(np.radians(GRID))) * np.sign(np.cos(np.radians(GRID - al)))
    assert math.isclose(prod.mean(), 2 / math.pi * math.asin(math.cos(math.radians(al))), abs_tol=1e-4)
    assert math.isclose((prod < 0).mean(), al / 180, abs_tol=1e-4)
assert math.isclose((A1 - A0) / 180, 0.278, abs_tol=5e-4)

ALT = ("A circle with two unit vectors u and v from the centre and the angle of 50 degrees between them. Two lines "
       "through the centre are orthogonal to u and to v. The two opposite sectors between the lines, each with the "
       "same angle, are shaded.")


@figure("p8-rvd-signs", size=(HALF, 2.3), alt=ALT)
def signs(c):
    c.view(-1.3, 1.3, -1.25, 1.25)
    for s in (100, 280):
        pts = [(0, 0)] + [unit(a) for a in np.linspace(s, s + A1 - A0, 41)]
        c.region(pts, color="accent")
    c.circle((0, 0), 1, color="ink", width=0.6)
    for a in (A0, A1):
        c.segment(unit(a + 90, 1.17), unit(a + 270, 1.17), color="ink", width=0.6, dash="dashed")
    c.arrow((0, 0), unit(A0), color="accent", width=1.2)
    c.arrow((0, 0), unit(A1), color="accent", width=1.2)
    c.label(unit(A0), "u", pos=A0)
    c.label(unit(A1), "v", pos=A1)
    c.angle((0, 0), unit(A0), unit(A1), r=14)
    c.label(unit((A0 + A1) / 2, 0.42), r"\alpha", pos="center", size="footnotesize")
    c.label(unit(125, 0.62), r"\alpha", pos="center", size="footnotesize")
    c.label(unit(305, 0.62), r"\alpha", pos="center", size="footnotesize")
