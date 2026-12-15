"""N2, Chapter 13, fig:green-flux-boundary.

The field F(x, y) = (x, y)/2 on the disc of radius 1.5. Grey arrows show the field at grid points inside the disc.
At eight points of the boundary circle the field is drawn in colour; there it equals 0.75 n, a multiple of the
outward unit normal n.

The method: the program checks that F . n = 0.75 on the circle, that the divergence is 1 by central differences,
and that the flux, summed over 4000 pieces of the circle, equals the area 2.25 pi of the disc.
"""

import math

import numpy as np

from mhb.figlib import figure

R = 1.5


def F(x, y):
    return np.array([x / 2, y / 2])


h = 1e-5
for x, y in ((0.2, 0.3), (-1.0, 0.4)):
    div = (F(x + h, y)[0] - F(x - h, y)[0] + F(x, y + h)[1] - F(x, y - h)[1]) / (2 * h)
    assert abs(div - 1) < 1e-9
M = 4000
FLUX = 0.0
for k in range(M):
    t = 2 * math.pi * (k + 0.5) / M
    n = np.array([math.cos(t), math.sin(t)])
    assert abs(F(*(R * n)) @ n - 0.75) < 1e-12
    FLUX += F(*(R * n)) @ n * R * 2 * math.pi / M
assert abs(FLUX - 2.25 * math.pi) < 1e-9
ALT = ("A circle of radius 1.5 around the origin, with its inside shaded. Small grey arrows inside the disc point "
       "away from the origin and grow with the distance from it. At eight points of the circle, arrows in colour "
       "point straight outward, along the normal n of the circle.")


@figure("n2-flux-boundary", size=(2.6, 2.6), alt=ALT)
def flux(c):
    c.view(-2.5, 2.5, -2.5, 2.5)
    c.circle((0, 0), R, color="accent", width=1.2, fill=None)
    c.region([(R * math.cos(t), R * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="accent", k=0.9)
    for x in np.arange(-1.0, 1.01, 0.5):
        for y in np.arange(-1.0, 1.01, 0.5):
            if 0 < x * x + y * y < 1.3:
                c.arrow((x, y), np.array([x, y]) + 0.6 * F(x, y), color="muted", width=0.6)
    for k in range(8):
        t = k * math.pi / 4
        n = np.array([math.cos(t), math.sin(t)])
        c.arrow(R * n, R * n + F(*(R * n)), color="accent", width=1.1)
    c.label((2.1, 0), r"0.75\,\mathbf{n}", pos="above", color="accent", size="small")
    c.point((0, 0), "0", pos="below left")
