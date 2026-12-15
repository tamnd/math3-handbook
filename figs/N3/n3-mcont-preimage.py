"""N3, Chapter 5, fig:mcont-preimage.

The preimage of an open set under a continuous map is open. The map is f(z) = z^2 of the plane, in complex numbers,
and the open set is the disc V of radius r = 0.8 about 1. Its preimage is the set of the z with |z^2 - 1| < 0.8, the
inside of a Cassini oval, which here has two pieces, one about 1 and one about -1.

The method: the boundary |z^2 - 1| = r consists of the points z = ±sqrt(1 + r e^(it)). Since r < 1, the number
1 + r e^(it) has a positive real part, so the principal square root is continuous and the two signs give two closed
curves. The program checks |z^2 - 1| = r on them, that 0 is outside the preimage, and that a grid point is inside the
curves exactly when |z^2 - 1| < r.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R = 0.8
TS = [2 * math.pi * k / 300 for k in range(300)]
RIGHT = [cmath.sqrt(1 + R * cmath.exp(1j * t)) for t in TS]
LEFT = [-z for z in RIGHT]
for z in RIGHT + LEFT:
    assert abs(abs(z * z - 1) - R) < 1e-12
assert abs(0 * 0 - 1) > R


def inside(poly, p):
    """Ray casting: whether the point p lies inside the closed polygon."""
    n, res = len(poly), False
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if (a.imag > p.imag) != (b.imag > p.imag):
            x = a.real + (p.imag - a.imag) * (b.real - a.real) / (b.imag - a.imag)
            if x > p.real:
                res = not res
    return res


for i in range(-30, 31):
    for j in range(-15, 16):
        p = complex(i / 20 + 0.0013, j / 20 + 0.0007)
        if abs(abs(p * p - 1) - R) > 0.02:
            assert (inside(RIGHT, p) or inside(LEFT, p)) == (abs(p * p - 1) < R)
SH = 3.9
ALT = ("Two panels with an arrow labelled z maps to z squared from left to right. On the right, a shaded disc V "
       "about the point 1. On the left, its preimage: two shaded oval pieces, one about 1 and one about -1, with "
       "the point 0 between them outside both.")


@figure("n3-mcont-preimage", size=(FULL, 1.9), alt=ALT)
def pre(c):
    c.view(-1.7, 5.75, -1.0, 1.0)
    for piece in (RIGHT, LEFT):
        c.region([(z.real, z.imag) for z in piece], color="series1")
        c.path([(z.real, z.imag) for z in piece], color="series1", width=0.9, closed=True)
    c.segment((-1.6, 0), (1.6, 0), color="muted", width=0.4)
    c.segment((0, -0.9), (0, 0.9), color="muted", width=0.4)
    for x, s in ((1, "1"), (-1, "-1")):
        c.point((x, 0), r=1.1)
        c.label((x, 0), s, pos="below", size="scriptsize", gap=2)
    c.point((0, 0), r=1.1)
    c.label((0, 0), "0", pos="below left", size="scriptsize", gap=2)
    c.label((0.0, 0.75), "f^{-1}(V)", pos="right", size="footnotesize", color="series1")
    c.segment((SH - 0.9, 0), (SH + 1.95, 0), color="muted", width=0.4)
    c.segment((SH, -0.9), (SH, 0.9), color="muted", width=0.4)
    c.region([(SH + 1 + R * math.cos(t), R * math.sin(t)) for t in TS], color="series2")
    c.circle((SH + 1, 0), R, color="series2", width=0.9)
    c.point((SH + 1, 0), r=1.1)
    c.label((SH + 1, 0), "1", pos="below", size="scriptsize", gap=2)
    c.point((SH, 0), r=1.1)
    c.label((SH, 0), "0", pos="below left", size="scriptsize", gap=2)
    c.label((SH + 1.55, 0.7), "V", pos="right", size="footnotesize", color="series2")
    c.arrow((1.75, 0.6), (SH - 0.75, 0.6), color="ink", width=0.6)
    c.label(((SH - 0.75 + 1.75) / 2, 0.6), "z \\mapsto z^2", pos="above", size="footnotesize")
