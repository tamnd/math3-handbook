"""D15, Chapter 7, fig:dimr-simhash. SimHash in the plane of x and y, with the angle theta = 55 degrees between them.
The half plane of x is the set of directions g with <g, x> >= 0, bounded by the line orthogonal to x; the same for y.
The two half planes differ on the sectors from 90 to 145 degrees and from 270 to 325 degrees, each of angle theta.

The program checks, at 3600 directions, that the signs of <g, x> and <g, y> differ exactly in the two shaded sectors,
so that the share of such directions is theta/180 degrees.
"""

import math

from mhb.figlib import figure, style

TH = 55
X = (1.0, 0.0)
Y = (math.cos(math.radians(TH)), math.sin(math.radians(TH)))
SECTORS = [(90, 90 + TH), (270, 270 + TH)]


def inside(a):
    return any(lo < a < hi for lo, hi in SECTORS)


diff = 0
for i in range(3600):
    a = (i + 0.5) / 10
    g = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    sx = g[0] * X[0] + g[1] * X[1] >= 0
    sy = g[0] * Y[0] + g[1] * Y[1] >= 0
    assert (sx != sy) == inside(a), a
    diff += sx != sy
assert diff == 2 * TH * 10

ALT = ("A circle around the origin with two arrows from the origin: x points to the right and y points up and to "
       "the right, at the angle theta from x. A dashed vertical line through the origin bounds the half plane of x, "
       "and a dashed line orthogonal to y bounds the half plane of y. Two opposite sectors of the disc between the "
       "dashed lines are shaded, one in the upper left and one in the lower right; each has the angle theta.")


@figure("d15-dimr-simhash", size=(3.2, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for lo, hi in SECTORS:
        pts = [(0, 0)] + [(math.cos(math.radians(lo + (hi - lo) * t / 40)), math.sin(math.radians(lo + (hi - lo) * t / 40)))
                          for t in range(41)]
        c.region(pts, color="accent")
    c.circle((0, 0), 1, color="muted", width=style.CTRL)
    c.segment((0, -1.15), (0, 1.15), color="ink", width=style.CTRL, dash="dashed")
    n = (math.cos(math.radians(TH + 90)), math.sin(math.radians(TH + 90)))
    c.segment((-1.15 * n[0], -1.15 * n[1]), (1.15 * n[0], 1.15 * n[1]), color="ink", width=style.CTRL,
              dash="dashed")
    c.arrow((0, 0), X, label="x", pos="below right")
    c.arrow((0, 0), Y, label="y", pos="above right")
    c.angle((0, 0), X, Y, label=r"\theta", r=14)
