"""N5, Chapter 3, fig:cint-hole.

The annulus 1 < |z| < 2 and the circle C(0, 1.5) in it. The integral of 1/z along the circle is 2 pi i, so the circle
is not null-homotopic in the annulus. The dashed circles are the curves s -> 1.5 (1 - t) e^{2 pi i s} of the straight
homotopy to the centre for t = 1/3 and t = 2/3; for t >= 1/3 they leave the annulus.

The method: the program computes the integral of 1/z over C(0, 1.5) by the trapezoid rule and checks 2 pi i, and
checks the radii 1 and 0.5 of the two dashed circles.
"""

import cmath
import math

from mhb.figlib import FULL, figure

M = 64
I = sum(1 / (1.5 * cmath.exp(2j * math.pi * k / M)) * 1.5 * cmath.exp(2j * math.pi * k / M)
        for k in range(M)) * 2j * math.pi / M
assert abs(I - 2j * math.pi) < 1e-12
RADII = [1.5 * (1 - t) for t in (1 / 3, 2 / 3)]
assert abs(RADII[0] - 1) < 1e-12 and abs(RADII[1] - 0.5) < 1e-12
ALT = ("An annulus between radii 1 and 2, shaded, with a white hole in the middle. The circle of radius 1.5 runs "
       "through the middle of the ring, with an arrow counterclockwise. Two dashed circles of radii 1 and 0.5 "
       "show the circle shrinking towards the centre: the first lies on the inner edge of the ring, the second in "
       "the hole.")


def ring(r1, r2, m=200):
    outer = [(r2 * math.cos(2 * math.pi * k / m), r2 * math.sin(2 * math.pi * k / m)) for k in range(m + 1)]
    inner = [(r1 * math.cos(-2 * math.pi * k / m), r1 * math.sin(-2 * math.pi * k / m)) for k in range(m + 1)]
    return outer + inner


@figure("n5-cint-hole", size=(FULL * 0.5, 2.3), aspect="equal", alt=ALT)
def hole(c):
    c.region(ring(1, 2), color="accent", k=0.85)
    c.circle((0, 0), 2, color="muted", width=0.5)
    c.circle((0, 0), 1, color="muted", width=0.5)
    c.circle((0, 0), 1.5, color="accent", width=1.2)
    c.arrow((1.5 * math.cos(0.7), 1.5 * math.sin(0.7)), (1.5 * math.cos(0.85), 1.5 * math.sin(0.85)), color="accent")
    for r in RADII:
        c.circle((0, 0), r, color="ink", width=0.5, dash="dashed")
    c.point((0, 0), "0", pos="below")
    c.label((1.5 * math.cos(-0.8), 1.5 * math.sin(-0.8)), "C(0, 1.5)", pos="below right", size="footnotesize")
