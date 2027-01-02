"""G27, Chapter 5, fig:indd-partition. A partition L between two closed sets A and B of a square.

The square is [0, 4] x [0, 3]. The set A is a closed disc of radius 0.55 at (0.9, 1.5), and B is a closed
disc of radius 0.55 at (3.1, 1.5). The partition L is the closed band between the wavy curves
x = 1.75 + 0.15 sin(2 y) and x = 2.25 + 0.15 sin(2 y); U is the open part on its left and W the open part on its
right. The left edge of the band, in the accent colour, is the boundary of U. The program checks that A lies in
U and B in W, and that the band has positive width.
"""

import math

from mhb.figlib import FULL, figure

N = 60
YS = [3.0 * k / N for k in range(N + 1)]


def left(y):
    return 1.75 + 0.15 * math.sin(2 * y)


def right(y):
    return 2.25 + 0.15 * math.sin(2 * y)


AX, BX, CY, R = 0.9, 3.1, 1.5, 0.55
assert all(right(y) - left(y) > 0.4 for y in YS)
assert AX + R < min(left(y) for y in YS) and BX - R > max(right(y) for y in YS)

ALT = ("A rectangle split by a vertical wavy band labelled L. A disc A lies in the part U on the left of the band, "
       "and a disc B lies in the part W on the right. The left edge of the band is highlighted as the boundary "
       "of U.")


def disc(cx, cy, r):
    return [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [2 * math.pi * k / 72 for k in range(72)]]


@figure("g27-indd-partition", size=(FULL * 0.8, 2.2), panels=1, alt=ALT)
def plot(c):
    c.polygon([(0, 0), (4, 0), (4, 3), (0, 3)], color="ink", width=0.8)
    band = [(left(y), y) for y in YS] + [(right(y), y) for y in reversed(YS)]
    c.region(band, color="muted", k=0.7)
    c.curve([(right(y), y) for y in YS], color="muted", width=0.8)
    c.curve([(left(y), y) for y in YS], color="accent", width=1.6)
    c.region(disc(AX, CY, R), color="ink", k=0.82, edge="ink")
    c.region(disc(BX, CY, R), color="ink", k=0.82, edge="ink")
    c.label((AX, CY), "A", pos="center")
    c.label((BX, CY), "B", pos="center")
    c.label((0.6, 2.55), "U", pos="center")
    c.label((3.4, 2.55), "W", pos="center")
    c.label((2.0 + 0.15 * math.sin(5.1), 2.55), "L", pos="center")
    c.label((left(0.5), 0.5), r"\partial U", pos="left", color="accent", size="footnotesize")
    c.view(-0.1, 4.1, -0.1, 3.1)
