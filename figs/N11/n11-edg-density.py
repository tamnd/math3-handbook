"""N11, Chapter 9, fig:edg-density. The complement of a domain near a corner and near two cusps."""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def outside(inside, r, n=300):
    """The part of the ball of radius r around 0 that is not in the domain."""
    pts = [(r * (2 * i + 1 - n) / n, r * (2 * j + 1 - n) / n) for i in range(n) for j in range(n)]
    ball = [q for q in pts if math.hypot(*q) < r]
    return sum(not inside(*q) for q in ball) / len(ball)


CORNER = 0.9


def corner(x, y):
    return x > 0 and abs(y) < CORNER * x


def cusp(x, y):
    return x > 0 and abs(y) < 0.6 * x * x


PART = 1 - math.atan(CORNER) / math.pi
for R in (0.8, 0.2):
    assert abs(outside(corner, R) - PART) < 0.01
    assert abs(1 - outside(cusp, R) - 1.2 * R / (3 * math.pi)) < 0.02
ALT = ("Three squares with a point x in the middle and two dashed circles around it. (a) The shaded domain is a "
       "wedge to the right of x. (b) The shaded domain is a thin spike to the right of x. (c) The domain is "
       "everything except a white thin spike to the right of x.")


@figure("n11-edg-density", size=(FULL * 0.9, 1.9), panels=3, aspect="equal", alt=ALT)
def draw(one, two, three):
    shade = tint("ink", 0.78)
    top = [(i / 40, 0.6 * (i / 40) ** 2) for i in range(41)]
    spike = top + [(x, -y) for x, y in top[::-1]][:-1]
    wedge = [(0, 0), (1, CORNER), (1, -CORNER)]
    square = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for c in (one, two, three):
        c.view(-1.04, 1.04, -1.04, 1.04)
    one.polygon(wedge, fill=shade, color=None, layer=0)
    two.polygon(spike, fill=shade, color=None, layer=0)
    three.polygon(square, fill=shade, color=None, layer=0)
    three.polygon(spike, fill="white", color=None, layer=1)
    for c, line in ((one, [wedge[1], wedge[0], wedge[2]]), (two, top[::-1] + [(x, -y) for x, y in top[1:]]),
                    (three, top[::-1] + [(x, -y) for x, y in top[1:]])):
        c.path(line, color="accent", width=1.3)
        for r in (0.4, 0.8):
            c.path([(r * math.cos(math.pi * i / 60), r * math.sin(math.pi * i / 60)) for i in range(121)], color="ink",
                   width=0.8, dash="dashed")
        c.point((0, 0), color="ink", r=2)
        c.label((0, 0), "x", pos="left")
    one.label((0.62, 0), "U", pos="center")
    two.label((0.61, 0), "U", pos="center")
    three.label((-0.6, 0.82), "U", pos="center")
