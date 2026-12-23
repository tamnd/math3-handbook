"""G17, Chapter 9, fig:catz-centre.

Two circles of radius 1.5 whose centres have the distance 1.8, a set Y inside both, and the circle of radius 1.2 around
the midpoint of the centres. The program checks that Y lies inside all three circles.
"""

import math

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

R, D = 1.5, 1.8
SMALL = math.sqrt(R * R - D * D / 4)
assert math.isclose(SMALL, 1.2)
A, B = (-D / 2, 0.0), (D / 2, 0.0)
SET = []
for i in range(180):
    t = 2 * math.pi * i / 180
    r = 1 + 0.13 * math.cos(3 * t + 0.6) + 0.07 * math.sin(5 * t)
    SET.append((0.43 * r * math.cos(t), 0.86 * r * math.sin(t)))
for p in SET:
    assert math.dist(p, A) < R and math.dist(p, B) < R and math.dist(p, (0, 0)) < SMALL
assert max(math.dist(p, A) for p in SET) > 1.3
ALT = ("Two overlapping circles of the same radius with the centres x and x'. A shaded set Y lies in the part that they "
       "have in common. A smaller coloured circle around the midpoint m of the two centres contains this whole part.")


@figure("g17-catz-centre", size=(WIDE, 2.5), alt=ALT)
def centre(c):
    c.path(SET, color="ink", width=0.6, closed=True, fill=tint("accent", 0.75))
    c.circle(A, R, color="ink", width=0.9)
    c.circle(B, R, color="ink", width=0.9)
    c.circle((0, 0), SMALL, color="accent", width=1.6)
    c.path([A, B], color="muted", width=0.6)
    c.path([(0, 0), (0, SMALL)], color="accent", width=0.6)
    c.label((0, 0.3), "1.2", pos="right", color="accent", size="footnotesize")
    for p, name, pos in ((A, "x", "below"), (B, "x'", "below"), ((0, 0), "m", "below")):
        c.point(p, name, pos=pos, r=1.9)
    for p, s, pos in ((A, 145, "above right"), (B, 35, "above left")):
        t = math.radians(s)
        c.path([p, (p[0] + R * math.cos(t), p[1] + R * math.sin(t))], color="muted", width=0.6)
        c.label((p[0] + 0.55 * R * math.cos(t), p[1] + 0.55 * R * math.sin(t)), "1.5", pos=pos,
                size="footnotesize")
    c.label((-0.02, -0.55), "Y", pos="center")
