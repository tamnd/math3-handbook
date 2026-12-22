"""G6, Chapter 3, fig:sdf-sphere-pole. The differential dz on the sphere, in the charts z and w = 1/z.

At each point the arrow points in the direction v in which dz(v) is real and positive; all arrows have one length.
(a) In the chart z the direction is 1 at each point. (b) In the chart w, dz = -dw/w^2, so v is a positive multiple of
-w^2, with the angle 2 theta + pi at w = r e^{i theta}. The arrows are drawn at 12 points of |w| = 1, at 8 points of
|w| = 0.55, and centred at the points. The program checks that dz(v) is real and positive for each arrow, and that the
angle of v grows by 4 pi along a circle round w = 0.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def direction(w):
    """The unit vector v with -v/w^2 > 0."""
    v = -w * w
    return v / abs(v)


PTS = [r * cmath.exp(2j * math.pi * k / n) for r, n in ((1.0, 12), (0.55, 8)) for k in range(n)]
for w in PTS:
    c = -direction(w) / w ** 2
    assert abs(c.imag) < 1e-12 and c.real > 0
    assert abs(cmath.exp(1j * (2 * cmath.phase(w) + math.pi)) - direction(w)) < 1e-12
ang = np.unwrap([cmath.phase(direction(cmath.exp(1j * t))) for t in np.linspace(0, 2 * math.pi, 400)])
assert abs(ang[-1] - ang[0] - 4 * math.pi) < 1e-9

ALT = ("Two panels. (a) The plane of the chart z: a square grid of short arrows, all "
       "pointing to the right. (b) The plane of the chart w: arrows of the same length at points of two circles "
       "round 0. On the positive real axis the arrow points to the left, on the imaginary axis to the right, and "
       "along each circle the arrows turn twice.")

LEN = 0.27


def arrow(c, z, d):
    c.arrow((z.real - LEN * d.real / 2, z.imag - LEN * d.imag / 2),
            (z.real + LEN * d.real / 2, z.imag + LEN * d.imag / 2), color="ink", width=0.9)


@figure("g6-sdf-sphere-pole", size=(FULL * 0.85, 2.4), panels=2, share=True, alt=ALT)
def plot(a, b):
    for i in range(-2, 3):
        for j in range(-2, 3):
            arrow(a, complex(i * 0.5, j * 0.5), 1 + 0j)
    a.label((0, -1.2), "z", pos="below", size="small")
    for r in (1.0, 0.55):
        b.circle((0, 0), r, color="muted", width=0.45)
    for w in PTS:
        arrow(b, w, direction(w))
    b.point((0, 0), r=1.8, color="accent")
    b.label((0, 0), "0", pos="below right", size="footnotesize")
    b.label((0, -1.2), "w = 1/z", pos="below", size="small")
