"""N11, Chapter 7, fig:ecz-kernel. Level lines of the kernel xy / (pi r^4) in the plane.

In polar coordinates the kernel is sin(2t) / (2 pi r^2), so the level line for c > 0 is
r = sqrt(sin(2t) / (2 pi c)). The program checks the formula, the integral over a circle and over a ring.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def kernel(x, y):
    return x * y / (math.pi * (x * x + y * y) ** 2)


def radius(c, t):
    return math.sqrt(max(0.0, math.sin(2 * t)) / (2 * math.pi * c))


for C, A in ((0.2, 0.4), (1.0, 1.2)):
    assert abs(kernel(radius(C, A) * math.cos(A), radius(C, A) * math.sin(A)) - C) < 1e-12
M = 4000
TURN = [2 * math.pi * (i + 0.5) / M for i in range(M)]
assert abs(sum(kernel(math.cos(t), math.sin(t)) for t in TURN)) < 1e-9
MASS = sum(abs(kernel(math.cos(t), math.sin(t))) for t in TURN) * 2 * math.pi / M
assert abs(MASS * math.log(2) - 2 / math.pi * math.log(2)) < 1e-5

LEVELS = [0.04 * 2 ** k for k in range(8)]
ALT = ("Four families of loops that start and end at the center, one family in each quadrant. The loops in the upper "
       "right and the lower left quadrant are solid, the others are dashed. The loops get smaller toward the center. "
       "Two light rings around the center, one with half the radii of the other.")


@figure("n11-ecz-kernel", size=(FULL * 0.55, 2.7), aspect="equal", alt=ALT)
def draw(c):
    c.view(-2.05, 2.05, -2.05, 2.05)
    for r in (0.8, 0.4):
        ring = [(2 * r * math.cos(2 * math.pi * i / 90), 2 * r * math.sin(2 * math.pi * i / 90)) for i in range(91)]
        hole = [(x / 2, y / 2) for x, y in reversed(ring)]
        c.path(ring + hole, color=None, closed=True, fill=tint("ink", 0.93 if r == 0.8 else 0.86), layer=0)
    for v in LEVELS:
        loop = [math.pi / 2 * (1 - math.cos(math.pi * i / 60)) / 2 for i in range(61)]
        pts = [(radius(v, t) * math.cos(t), radius(v, t) * math.sin(t)) for t in loop]
        for sx, sy in ((1, 1), (-1, -1), (-1, 1), (1, -1)):
            c.path([(sx * x, sy * y) for x, y in pts], color="accent" if sx == sy else "ink", width=0.8,
                   dash="solid" if sx == sy else "dashed", closed=True)
    c.segment((-2, 0), (2, 0), color="muted", width=0.5)
    c.segment((0, -2), (0, 2), color="muted", width=0.5)
    c.text((1.75, 1.75), "$+$")
    c.text((-1.75, 1.75), "$-$")
