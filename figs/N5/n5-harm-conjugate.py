"""N5, Chapter 8, fig:harm-conjugate.

The level curves of log|z| (the circles |z| = 0.5, 1, 1.5, 2) and of arg z (the rays at the angles k pi/6). The
negative real axis, where Arg z jumps by 2 pi, is drawn dashed.

The method: the program checks at sample points that the gradients of log|z| and arg z are orthogonal and of equal
length, as the Cauchy-Riemann equations say.
"""

import math

from mhb.figlib import HALF, figure

RADII = [0.5, 1.0, 1.5, 2.0]
ANGLES = [k * math.pi / 6 for k in range(12)]
for x, y in [(0.3, 1.1), (-1.2, 0.4), (0.7, -0.9)]:
    r2 = x * x + y * y
    gu = (x / r2, y / r2)
    gv = (-y / r2, x / r2)
    assert abs(gu[0] * gv[0] + gu[1] * gv[1]) < 1e-15
    assert abs(math.hypot(*gu) - math.hypot(*gv)) < 1e-15
ALT = ("Four circles about the origin of radii 0.5, 1, 1.5 and 2, and twelve rays from the origin at angles of 30 "
       "degrees. The ray along the negative real axis is dashed. Circles and rays cross at right angles.")


@figure("n5-harm-conjugate", size=(HALF, 2.3), aspect="equal", alt=ALT)
def conjugate(a):
    a.view(-2.4, 2.4, -2.3, 2.3)
    for r in RADII:
        a.circle((0, 0), r, color="series1", width=0.7)
    for t in ANGLES:
        q = (2.2 * math.cos(t), 2.2 * math.sin(t))
        if abs(t - math.pi) < 1e-9:
            a.segment((0, 0), q, color="ink", width=1.0, dash="dashed")
        else:
            a.segment((0, 0), q, color="series2", width=0.6)
    a.point((0, 0), r=1.3)
    a.label((2.0, 0), "2", pos="below right", size="scriptsize")
    a.label((1.0, 0), "1", pos="below right", size="scriptsize")
