"""N11, Chapter 3, fig:ewk-ellipse. Ellipses A(x) xi . xi = 1 at several points between two circles.

A(x) is symmetric with eigenvalues in [1, 4]. The half axes of the ellipse are the eigenvalues to the power -1/2, so
they lie in [1/2, 1]. The program checks this for all points of both ellipses.
"""

import math

from mhb.figlib import FULL, figure

STEP = 2.3
CENTERS = [(STEP * i, STEP * j) for j in range(3) for i in range(4)]
W, H = STEP * 3, STEP * 2


def slow(x, y):
    """The angle of the first eigenvector and the two eigenvalues, a smooth change."""
    return 0.2 + 0.24 * x / STEP * 1.6 + 0.35 * y / STEP, 1.1 + 0.25 * y / STEP, 3.8 - 0.55 * x / STEP


def two_values(x, y):
    return (math.pi / 4, 1.0, 4.0) if in_layer(x, y) else (0.0, 2.2, 2.2)


def in_layer(x, y):
    """The composite: a slanted layer of a second material."""
    return abs(x - 0.55 * y - 0.33 * W) < 1.35


def ellipse(p, law, n=72):
    th, l1, l2 = law(*p)
    assert 1 <= l1 <= 4 and 1 <= l2 <= 4
    r1, r2, c, s = l1 ** -0.5, l2 ** -0.5, math.cos(th), math.sin(th)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        a, b = r1 * math.cos(t), r2 * math.sin(t)
        q = (a * c - b * s, a * s + b * c)
        assert 0.5 - 1e-9 <= math.hypot(*q) <= 1 + 1e-9
        pts.append((p[0] + q[0], p[1] + q[1]))
    return pts


ALT = ("Two panels, each with twelve points in three rows. Around each point there are two dashed circles with the "
       "radii one half and 1, and an ellipse between them. (a) The ellipses turn and change their shape a little "
       "from point to point. (b) In a shaded slanted layer all ellipses are long and tilted by 45 degrees, and "
       "outside the layer they are circles.")
M = 1.2


@figure("n11-ewk-ellipse", size=(FULL * 0.95, 1.75), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    y0, y1 = -M, H + M
    band = [(0.55 * y + 0.33 * W + s, y) for s, y in ((-1.35, y0), (1.35, y0), (1.35, y1), (-1.35, y1))]
    two.polygon(band, fill="light!45", color="light!45", width=0.2, layer=0)
    for c, law in ((one, slow), (two, two_values)):
        c.polygon([(-M, -M), (W + M, -M), (W + M, H + M), (-M, H + M)], color="muted", width=0.5)
        for p in CENTERS:
            for r in (0.5, 1):
                c.circle(p, r, color="muted", width=0.4, dash="dashed")
            c.polygon(ellipse(p, law), color="accent", width=1.0)
            c.point(p, color="ink", r=0.7)
