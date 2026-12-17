"""G2, Chapter 11, fig:pdh-horocycles. Horocycles and equidistant curves in the disc.

The horocycles with the centre 1 are the circles |z - (1 - r)| = r inside the unit circle; the Cayley map sends them
to the horizontal lines Im w = const. The equidistant curves of the diameter from -i to i (accent) are the arcs of
the circles through -i, i and a point x of the real diameter; by the hyperboloid model the distance from z to the
diameter has sinh d = 2 |Re z| / (1 - |z|^2). The program checks both facts at sample points.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure
from hypkit import to_half

HORO = [0.22, 0.45, 0.7]
for r in HORO:
    ims = [to_half(1 - r + r * cmath.exp(1j * t)).imag for t in np.linspace(0.2, 2 * math.pi - 0.2, 50)]
    assert max(ims) - min(ims) < 1e-9


def equidistant(x, n=80):
    """The arc inside the disc of the circle through -i, i and the real point x."""
    cx = (x * x - 1) / (2 * x)
    r = abs(x - cx)
    a = math.atan2(1, -cx)  # the angle of i seen from the centre
    if x > 0:
        ts = np.linspace(-a, a, n)
    else:
        ts = np.linspace(a, 2 * math.pi - a, n)
    return [cx + r * cmath.exp(1j * t) for t in ts]


EQ = [0.3, 0.6, -0.3, -0.6]
for x in EQ:
    pts = equidistant(x)
    assert abs(pts[0] + 1j) < 1e-9 or abs(pts[0] - 1j) < 1e-9
    s = [2 * abs(z.real) / (1 - abs(z) ** 2) for z in pts[1:-1]]
    assert max(s) - min(s) < 1e-6 * max(s)
    assert abs(s[0] - 2 * abs(x) / (1 - x * x)) < 1e-6

ALT = ("The unit disc. Three circles of different sizes inside it all touch the unit circle at the point 1 on the "
       "right: horocycles. The vertical diameter from -i to i is in colour, and on each side of it two dashed arcs "
       "run from -i to i: equidistant curves.")


@figure("g2-pdh-horocycles", size=(2.7, 2.7), alt=ALT)
def horocycles(c):
    c.circle((0, 0), 1.0, color="ink", width=0.9)
    for r in HORO:
        c.circle((1 - r, 0), r, color="ink", width=0.8)
    c.curve([(0, -1), (0, 1)], width=1.2)
    for x in EQ:
        c.path([(z.real, z.imag) for z in equidistant(x)], color="ink", width=0.7, dash="dashed")
    c.point((1, 0), "1", pos="right")
    c.point((0, 1), "i", pos="above")
    c.point((0, -1), "-i", pos="below")
