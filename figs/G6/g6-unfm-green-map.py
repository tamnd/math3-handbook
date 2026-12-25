"""G6, Chapter 9, fig:unfm-green-map. The map f_p = exp(-(G_p + i G_p*)) of a plane region to the disc.

(a) The region g(D) for g(w) = w + 0.3 w^2 + 0.1i w^3, with p = g(0) = 0. Since 2*0.3 + 3*0.1 = 0.9 < 1, the map g is injective on
the closed disc and g' has no zero there. So the inverse of g is f_p for a suitable choice of G_p*, with G_p = -log|w| and
G_p* = -arg w at the point g(w). The solid closed curves are the images of the circles |w| = e^(-c) for c = 0.1, 0.25, 0.5, 1 and 2,
and the dashed curves are the images of the 12 radii with the angles 30k degrees.
(b) The circles and radii themselves. The program checks that the sampled boundary has no double point.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def g(w):
    return w + 0.3 * w * w + 0.1j * w ** 3


assert 2 * 0.3 + 3 * 0.1 < 1
TH = np.linspace(0, 2 * math.pi, 181)
EDGE = np.array([g(cmath.exp(1j * t)) for t in TH[:-1]])
for i in range(180):
    for j in range(i + 1, 180):
        # |g(z) - g(w)| >= (1 - 0.9)|z - w|
        assert abs(EDGE[i] - EDGE[j]) >= 0.1 * abs(cmath.exp(1j * TH[i]) - cmath.exp(1j * TH[j])) - 1e-12
LEVELS = [0.1, 0.25, 0.5, 1.0, 2.0]

ALT = ("Two panels. (a) A rounded region that is wide on the right and has a dent on the left. A point p in it is marked. Five solid "
       "closed curves go round p, and twelve dashed curves run from p to the edge and cross them at right angles. (b) The unit disc "
       "with five solid circles round the centre 0 and twelve dashed radii.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-unfm-green-map", size=(FULL * 0.95, 2.3), panels=2, alt=ALT)
def plot(a, b):
    for c, f in ((a, g), (b, lambda w: w)):
        for k in range(12):
            u = cmath.exp(1j * math.pi * k / 6)
            c.path([xy(f(r * u)) for r in np.linspace(0, 1, 50)], color="series2", width=0.6, dash="dashed")
        for v in LEVELS:
            c.path([xy(f(math.exp(-v) * cmath.exp(1j * t))) for t in TH[:-1]], color="series1", width=0.8, closed=True)
        c.path([xy(f(cmath.exp(1j * t))) for t in TH[:-1]], color="ink", width=1.0, closed=True)
        c.point((0, 0), r=1.6)
    q = 0.26 * cmath.exp(1j * math.radians(74))
    a.label(xy(g(q)), "p", pos="center", size="footnotesize")
    b.label(xy(q), "0", pos="center", size="footnotesize")
