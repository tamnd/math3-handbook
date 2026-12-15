"""N3, Chapter 6, fig:mcon-open-path.

An open connected set U of the plane in the shape of the letter C, with a path made of segments from a to b inside
it. Two small discs show that each point of U has a ball about it inside U; the set of the points joined to a by
such a path is open, and so is the set of the other points of U.

The method: U is the set of the points at a distance between 1 and 2 from the origin, with an angle between 30 and
330 degrees. The vertices of the path lie at radius 1.5; the program checks that the segments and the discs lie in U.
"""

import math

from mhb.figlib import FULL, figure

R0, R1, T0, T1 = 1.0, 2.0, 30.0, 330.0
ANG = (40, 100, 160, 220, 280, 320)
VERT = [(1.5 * math.cos(math.radians(a)), 1.5 * math.sin(math.radians(a))) for a in ANG]
DISCS = [((1.5 * math.cos(math.radians(130)), 1.5 * math.sin(math.radians(130))), 0.4),
         ((1.5 * math.cos(math.radians(250)), 1.5 * math.sin(math.radians(250))), 0.4)]


def inside(p):
    r = math.hypot(*p)
    t = math.degrees(math.atan2(p[1], p[0])) % 360
    return R0 < r < R1 and T0 < t < T1


for p, q in zip(VERT, VERT[1:]):
    for k in range(101):
        s = k / 100
        assert inside((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
for ctr, r in DISCS:
    for k in range(72):
        t = 2 * math.pi * k / 72
        assert inside((ctr[0] + r * math.cos(t), ctr[1] + r * math.sin(t)))
BOUND = ([(R1 * math.cos(math.radians(t)), R1 * math.sin(math.radians(t))) for t in range(30, 331)]
         + [(R0 * math.cos(math.radians(t)), R0 * math.sin(math.radians(t))) for t in range(330, 29, -1)])
ALT = ("A shaded region in the shape of the letter C, with a dashed boundary. A broken line of five segments runs "
       "inside it from a point a near the top end to a point b near the bottom end. Two small dotted discs lie inside "
       "the region.")


@figure("n3-mcon-open-path", size=(FULL * 0.5, 2.3), alt=ALT)
def openpath(c):
    c.view(-2.2, 2.2, -2.2, 2.2)
    c.region(BOUND, color="series1")
    c.path(BOUND, color="series1", width=0.6, dash="dashed", closed=True)
    for ctr, r in DISCS:
        c.circle(ctr, r, color="muted", width=0.5, dash="dotted")
    c.path(VERT, color="series2", width=1.1)
    c.point(VERT[0], r=1.5)
    c.label(VERT[0], "a", pos="right", size="footnotesize")
    c.point(VERT[-1], r=1.5)
    c.label(VERT[-1], "b", pos="right", size="footnotesize")
    c.label((-1.55, 1.55), "U", pos="above left", size="footnotesize", color="series1")
