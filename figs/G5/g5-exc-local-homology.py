"""G5, Chapter 7, fig:exc-local-homology. Local homology at an interior point and at a boundary point.

(a) The open unit disc about x = (0, 0) in R^2 is tinted, x is a hollow point, and the circle of radius rho = 0.55
about x is drawn in the accent. Radial arrows show the retraction r(y) = x + rho (y - x) / |y - x| of the punctured
disc onto that circle. (b) The line y_2 = 0 bounds the half-plane H^2 above it. The half-disc of radius 1 about
p = (0, 0) is tinted, p is a hollow point on the line, and the half circle of radius rho is drawn in the accent, with
the same radial arrows. The program checks that r maps sample points of the punctured half-disc into the half
circle, that it fixes the circle, and that the half circle is an arc, so it is contractible.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, tint

RHO = 0.55


def r(y, x=np.zeros(2)):
    d = y - x
    return x + RHO * d / np.linalg.norm(d)


for rad in np.linspace(0.05, 0.95, 10):
    for t in np.linspace(0, math.pi, 13):
        y = np.array([rad * math.cos(t), rad * math.sin(t)])
        q = r(y)
        assert abs(np.linalg.norm(q) - RHO) < 1e-12 and q[1] >= -1e-12
for t in np.linspace(0, 2 * math.pi, 25):
    y = RHO * np.array([math.cos(t), math.sin(t)])
    assert np.allclose(r(y), y)
ANGLES = [math.radians(a) for a in range(0, 360, 45)]
HALF_ANGLES = [a for a in ANGLES if a <= math.pi + 1e-9]
assert len(HALF_ANGLES) == 5 and HALF_ANGLES[0] == 0 and abs(HALF_ANGLES[-1] - math.pi) < 1e-9

ALT = ("Two panels. In the first, a shaded disc has a hollow centre point x and a coloured circle round x; short "
       "arrows from near x and from the edge of the disc point to the circle. In the second, a horizontal line bounds "
       "the half-plane above it, a shaded half-disc sits on the line with a hollow point p at the centre of its flat "
       "side, and a coloured half circle round p receives the same kind of arrows.")


def spokes(c, angles):
    for a in angles:
        u = np.array([math.cos(a), math.sin(a)])
        c.arrow(tuple(0.12 * u), tuple((RHO - 0.06) * u), color="muted", width=0.5)
        c.arrow(tuple(0.95 * u), tuple((RHO + 0.06) * u), color="muted", width=0.5)


def disc_pts(a0, a1, rad=1.0, n=90):
    return [(rad * math.cos(t), rad * math.sin(t)) for t in np.linspace(a0, a1, n)]


@figure("g5-exc-local-homology", size=(WIDE, 1.75), panels=2, alt=ALT)
def plot(a, b):
    a.view(-1.15, 1.15, -1.25, 1.15)
    a.circle((0, 0), 1.0, fill=tint("accent", 0.12), color="muted", width=0.6, dash="dashed")
    a.circle((0, 0), RHO, color="accent", width=1.3)
    spokes(a, ANGLES)
    a.point((0, 0), "x", pos="below", hollow=True)
    a.label((0.75, 0.85), "\\mathbb{R}^2", pos="center")
    a.label((-1.15, -1.15), "(a)", pos="right", math=False)
    b.view(-1.15, 1.15, -0.45, 1.15)
    b.path(disc_pts(0, math.pi), closed=True, fill=tint("accent", 0.12), color="muted", width=0.6, dash="dashed")
    b.segment((-1.15, 0), (1.15, 0), color="ink", width=1.0)
    b.arc((0, 0), RHO, 0, 180, color="accent", width=1.3)
    spokes(b, HALF_ANGLES)
    b.point((0, 0), "p", pos="below", hollow=True)
    b.label((0.85, 0.9), "\\mathbb{H}^2", pos="center")
    b.label((-1.15, -0.35), "(b)", pos="right", math=False)
