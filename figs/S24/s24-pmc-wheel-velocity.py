"""S24, Chapter 6, fig:pmc-wheel-velocity (05-pmc-speed.md).

The velocities of points of a rolling wheel of radius 1 whose centre moves at the speed 1. The point at the angle t
from the bottom has the velocity (1 - cos t, sin t): the sum of the velocity (1, 0) of the centre and the turning
velocity (-cos t, sin t). Each arrow is at right angles to the line from the contact point T, and its length is the
distance to T; the arrows are drawn at half scale. The line of each arrow passes through the top of the wheel.
The top moves at the speed 2, and T is at rest.
"""
import math

from mhb.figlib import WIDE, figure

TS = [math.pi / 3, math.pi / 2, 2 * math.pi / 3, math.pi, 4 * math.pi / 3, 3 * math.pi / 2, 5 * math.pi / 3]
S = 0.5  # arrows drawn at half scale
for t in TS:
    p = (-math.sin(t), 1 - math.cos(t))
    v = (1 - math.cos(t), math.sin(t))
    assert abs(v[0] * p[0] + v[1] * p[1]) < 1e-12  # at right angles to TP
    assert abs(math.hypot(*v) - math.hypot(*p)) < 1e-12

ALT = ("A circle of radius 1 standing on a ground line at the point T. From the centre a short arrow points right. "
       "From seven points of the rim, arrows show their velocities: the arrow at the top is horizontal and twice as "
       "long as the arrow at the centre, the arrows near the bottom are short, and each arrow is at right angles to "
       "the dashed line from T to its point.")


@figure("s24-pmc-wheel-velocity", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def wheel(c):
    c.segment((-1.8, 0), (2.4, 0), color="ink")
    c.circle((0, 1), 1, color="ink")
    for t in TS:
        p = (-math.sin(t), 1 - math.cos(t))
        v = (1 - math.cos(t), math.sin(t))
        if t in (TS[1], TS[3], TS[5]):
            c.helper((0, 0), p)
        c.arrow(p, (p[0] + S * v[0], p[1] + S * v[1]), color="accent", width=1.3)
        c.point(p, color="ink", r=1.4)
    c.arrow((0, 1), (S, 1), color="ink", width=1.1)
    c.point((0, 1), "C", pos="below left")
    c.point((0, 0), "T", pos="below")
