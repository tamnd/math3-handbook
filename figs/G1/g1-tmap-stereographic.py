"""G1, Chapter 2, fig:tmap-stereographic. Stereographic projection from the north pole N = (0, 1) of the circle.

The line through N and a point p = (u, v) of the circle, p != N, meets the x-axis at sigma(p) = u / (1 - v). The
inverse sends t to (2t, t^2 - 1) / (t^2 + 1). The program checks that each drawn image lies on the line through N and
p, and that the inverse formula gives p back.
"""

import math

from mhb.figlib import FULL, figure

N = (0.0, 1.0)


def sigma(p):
    return p[0] / (1 - p[1])


def inv(t):
    return (2 * t / (t * t + 1), (t * t - 1) / (t * t + 1))


ANGLES = [200, 250, 300, 345, 40]
LAB = 4                                   # the labelled point p, above the axis
PTS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in ANGLES]
for p in PTS:
    t = sigma(p)
    # N, p and (t, 0) are collinear
    assert abs((p[0] - N[0]) * (0 - N[1]) - (p[1] - N[1]) * (t - N[0])) < 1e-12
    q = inv(t)
    assert math.dist(p, q) < 1e-12
XMAX = 3.4
ALT = ("A circle of radius 1 centred at the origin, with the north pole N at the top, and the x-axis through its "
       "centre. Five points on the circle are joined to N by thin lines that meet the x-axis; the meeting "
       "points, the images of the points, are marked on the axis. One point p, above the axis, has its image sigma(p) far out on the right.")


@figure("g1-tmap-stereographic", size=(FULL, 2.1), alt=ALT)
def stereo(c):
    c.view(-XMAX - 0.2, XMAX + 0.2, -1.2, 1.3)
    c.segment((-XMAX, 0), (XMAX, 0), color="ink", width=0.6)
    c.label((XMAX, 0), r"\mathbb{R}", pos="below", size="footnotesize", gap=3)
    c.circle((0, 0), 1.0, color="ink", width=1.0)
    c.point(N, r=1.6, hollow=True)
    c.label(N, "N", pos="above", size="footnotesize", gap=3)
    for k, p in enumerate(PTS):
        t = sigma(p)
        assert abs(t) <= XMAX
        c.segment(N, p if p[1] < 0 else (t, 0), color="muted", width=0.5)
        c.point(p, r=1.4, color="accent")
        c.point((t, 0), r=1.4, color="accent")
    c.label(PTS[LAB], "p", pos="above right", size="footnotesize", color="accent", gap=2)
    c.label((sigma(PTS[LAB]), 0), r"\sigma(p)", pos="below", size="footnotesize", color="accent", gap=3)
    c.label((0, -1), "S^1", pos="below left", size="footnotesize", color="muted", gap=4)
