"""N5, Chapter 3, fig:cint-annulus.

The annulus 0.5 < |z| < 2.5 and the circles C(0, 1) and C(0, 2). The cycle C(0, 2) - C(0, 1) has the index 1 on the
ring between the circles and 0 on the disc |z| < 1 and outside |z| > 2, so its index is 0 at each point off the
annulus.

The method: the program computes the index of the cycle at sample points by sums of turning angles of polygons with
2000 corners, and checks the values 1 and 0. It also checks that the trapezoid rule gives the same integral of
e^z/z + 1/z^2 + 1/(z - 3) over both circles.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 2000


def circle(r):
    return [r * cmath.exp(2j * math.pi * k / N) for k in range(N)]


def index(poly, a):
    return sum(cmath.phase((poly[(k + 1) % N] - a) / (poly[k] - a)) for k in range(N)) / (2 * math.pi)


def cycle_index(a):
    return index(circle(2), a) - index(circle(1), a)


for a, want in ((0, 0), (0.3 + 0.2j, 0), (0.6, 0), (1.5, 1), (-1.2j, 1), (2.2, 0), (3, 0)):
    assert abs(cycle_index(a) - want) < 1e-9


def f(z):
    return cmath.exp(z) / z + 1 / z ** 2 + 1 / (z - 3)


def trap(r, m=128):
    return sum(f(r * cmath.exp(2j * math.pi * k / m)) * r * cmath.exp(2j * math.pi * k / m)
               for k in range(m)) * 2j * math.pi / m


assert abs(trap(1) - trap(2)) < 1e-12 and abs(trap(1) - 2j * math.pi) < 1e-12
ALT = ("An annulus between radii 0.5 and 2.5, drawn with thin boundary circles. Inside it, two circles of radii 1 "
       "and 2 about the origin, with arrows: the outer one counterclockwise and the inner one clockwise. The ring "
       "between them is shaded and marked n = 1. The small disc in the middle is marked n = 0, and so is the "
       "outside.")


def ring(r1, r2, m=200):
    outer = [(r2 * math.cos(2 * math.pi * k / m), r2 * math.sin(2 * math.pi * k / m)) for k in range(m + 1)]
    inner = [(r1 * math.cos(-2 * math.pi * k / m), r1 * math.sin(-2 * math.pi * k / m)) for k in range(m + 1)]
    return outer + inner


@figure("n5-cint-annulus", size=(FULL * 0.55, 2.4), aspect="equal", alt=ALT)
def annulus(c):
    c.region(ring(1, 2), color="accent", k=0.8)
    c.circle((0, 0), 2.5, color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), 0.5, color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), 2, color="accent", width=1.2)
    c.circle((0, 0), 1, color="accent", width=1.2)
    c.arrow((2 * math.cos(0.9), 2 * math.sin(0.9)), (2 * math.cos(1.05), 2 * math.sin(1.05)), color="accent")
    c.arrow((math.cos(1.05), math.sin(1.05)), (math.cos(0.85), math.sin(0.85)), color="accent")
    c.label((0, 1.5), "n = 1", pos="center", size="footnotesize")
    c.label((0, 0), "n = 0", pos="center", size="footnotesize")
    c.label((2.15, 1.85), "n = 0", pos="center", size="footnotesize")
    c.label((2 * math.cos(-0.6), 2 * math.sin(-0.6)), "C(0, 2)", pos="right", size="footnotesize")
    c.label((math.cos(-0.9), math.sin(-0.9)), "C(0, 1)", pos="below right", size="footnotesize")
