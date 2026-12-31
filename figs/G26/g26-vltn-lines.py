"""G26, Chapter 12, fig:vltn-lines. Random lines and a convex body.

The body is the ellipse with the half axes 1.2 and 0.7. A line is given by its normal angle theta in [0, pi) and its
signed distance p from the origin. The lines that meet the body have |p| <= h(theta), where h is the support
function, so their measure dp dtheta is the integral of the width 2 h(theta) over [0, pi). The program checks that
this integral is the perimeter, so that the normalized measure of fig:vltn-lines is the perimeter divided by pi, and
draws 16 lines with a fixed seed, the lines that meet the body in the accent colour.
"""

import math
import random

from mhb.figlib import FULL, figure

AX, BX = 1.2, 0.7
N = 20000


def h(t):
    return math.sqrt((AX * math.cos(t)) ** 2 + (BX * math.sin(t)) ** 2)


width_integral = sum(2 * h((k + 0.5) * math.pi / N) for k in range(N)) * math.pi / N
perimeter = sum(math.hypot(AX * math.sin((k + 0.5) * 2 * math.pi / N), BX * math.cos((k + 0.5) * 2 * math.pi / N))
                for k in range(N)) * 2 * math.pi / N
assert math.isclose(width_integral, perimeter, rel_tol=1e-9)

R = 2.0
rng = random.Random(12)
LINES = [(rng.uniform(0, math.pi), rng.uniform(-R, R)) for _ in range(16)]

ALT = ("An ellipse inside a dashed circle, and sixteen lines in random positions that cross the circle. The lines that cross the "
       "ellipse are drawn in colour and the others in grey.")


@figure("g26-vltn-lines", size=(FULL * 0.6, 2.6), alt=ALT)
def linesfig(a):
    a.view(-2.1, 2.1, -2.1, 2.1)
    a.circle((0.0, 0.0), R, color="muted", width=0.4, dash="dashed")
    ell = [(AX * math.cos(2 * math.pi * k / 120), BX * math.sin(2 * math.pi * k / 120)) for k in range(120)]
    a.region(ell, color="accent", k=0.8, edge="ink")
    for t, p in LINES:
        c, s = math.cos(t), math.sin(t)
        half = math.sqrt(R * R - p * p)
        q0 = (p * c - half * s, p * s + half * c)
        q1 = (p * c + half * s, p * s - half * c)
        hit = abs(p) <= h(t)
        a.segment(q0, q1, color="accent" if hit else "muted", width=0.7 if hit else 0.4)
