"""T3, Chapter 1, fig:ands-circle. The unit squares around the lattice points of a disc, between two circles.

The program checks the number 69 and that each corner of the union lies between the circles."""

import math

from mhb.figlib import figure, tint

X = 20
R, H = math.sqrt(X), math.sqrt(2) / 2
P = [(a, b) for a in range(-4, 5) for b in range(-4, 5) if a * a + b * b <= X]
assert len(P) == 69 and abs(math.pi * X - 62.8) < 0.05
assert max(math.hypot(abs(a) + 0.5, abs(b) + 0.5) for a, b in P) <= R + H
OUT = [(a, b) for a in range(-6, 7) for b in range(-6, 7) if (a, b) not in P]
assert min(math.hypot(max(abs(a) - 0.5, 0), max(abs(b) - 0.5, 0)) for a, b in OUT) >= R - H
ALT = ("69 dots at the lattice points of a disc, each in the middle of a unit square. Together the squares form a region "
       "with a stepped border. A small circle lies inside the region, a large circle lies around it, and the circle of "
       "radius square root of 20 between them crosses the border many times.")


@figure("t3-ands-circle", size=(3.2, 3.0), alt=ALT)
def circle(c):
    for a, b in P:
        c.polygon([(a - 0.5, b - 0.5), (a + 0.5, b - 0.5), (a + 0.5, b + 0.5), (a - 0.5, b + 0.5)],
                  fill=tint("accent", 0.8), color="muted", width=0.3)
        c.point((a, b), color="ink", r=0.9)
    c.circle((0, 0), R, color="accent", width=1.2)
    for r in (R - H, R + H):
        c.circle((0, 0), r, color="ink", width=0.7, dash="dashed")
