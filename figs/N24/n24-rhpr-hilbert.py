"""N24, Chapter 8, fig:rhpr-hilbert. The direction t on the circle and the solution F(z) = 1 - z^2 of Re(F/t) = 0.

The program checks that F(t) is perpendicular to t at the 16 points and that F has its only zeros at 1 and -1.
"""

import cmath
import math

from mhb.figlib import FULL, figure

POINTS = [cmath.exp(2j * math.pi * k / 16) for k in range(16)]


def field(z):
    return 1 - z * z


assert all(abs((t.conjugate() * field(t)).real) < 1e-12 for t in POINTS)
assert max(abs(field(t)) for t in POINTS) < 2 + 1e-12 and [k for k, t in enumerate(POINTS) if abs(field(t)) < 1e-12] == [0, 8]

INSIDE = [complex(x, y) / 4 for x in range(-3, 4) for y in range(-3, 4) if x * x + y * y < 15]

ALT = ("Two pictures of the unit circle. Left, at 16 points a short arrow points straight outward, and a second arrow lies along the "
       "tangent. The tangent arrows point to the right in both halves of the circle, are longest at the top and at the bottom, and "
       "are 0 at 1 and -1. Right, arrows at a grid of points in the disc. They point mostly to the right, and they are short near 1 "
       "and -1.")


@figure("n24-rhpr-hilbert", size=(FULL * 0.95, 2.5), panels=2, alt=ALT)
def hilbert(left, right):
    for c in (left, right):
        c.view(-1.45, 1.45, -1.45, 1.45)
        c.circle((0, 0), 1, color="ink", width=1.0)
    for t in POINTS:
        left.vector((t.real, t.imag), (t.real / 3, t.imag / 3), color="muted", width=0.8)
        v = field(t) / 3
        if abs(v) > 1e-9:
            left.vector((t.real, t.imag), (v.real, v.imag), color="series1", width=1.2)
        else:
            left.point((t.real, t.imag), color="series1", r=2.0)
    left.caption = r"$\lambda(t) = t$ and $F(t)$"
    for z in INSIDE:
        v = field(z) / 6
        right.vector((z.real, z.imag), (v.real, v.imag), color="series1", width=0.9)
    for x in (-1, 1):
        right.point((x, 0), color="series1", r=2.0)
    right.caption = r"$F(z) = 1 - z^2$"
