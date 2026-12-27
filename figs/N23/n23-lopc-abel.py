"""N23, Chapter 10, fig:lopc-abel. Four beads on a cycloid that reach the lowest point at the same moment.

The arc length from the lowest point is S = 4a sin(phi/2). A bead moves by S = S_0 cos(omega t), and the time of descent is
pi/(2 omega).
"""

import math

from mhb.figlib import FULL, figure

HEIGHTS = (2.0, 1.4, 0.5, 0.1)
COLORS = ("series1", "series2", "series3", "series4")


def at(phi):
    return phi + math.sin(phi), 1 - math.cos(phi)


def bead(h, part):
    """The place of the bead from the height h after the given part of the time of descent."""
    q = math.sqrt(h / 2) * math.cos(part * math.pi / 2)
    return at(2 * math.asin(min(1.0, q)))


for _h in HEIGHTS:
    assert abs(bead(_h, 0)[1] - _h) < 1e-12 and abs(bead(_h, 1)[1]) < 1e-12

ALT = ("A curve starts flat at the lowest point on the left, rises to the right and ends vertically at the height 2. Four large "
       "points of different colors lie on it at the heights 2, 1.4, 0.5 and 0.1. Below each there are three small points of the same "
       "color, with distances that grow at first and are nearly equal later.")


@figure("n23-lopc-abel", size=(FULL * 0.8, 3.1), alt=ALT)
def abel(c):
    c.axes(0, 3.4, 0, 2.05, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2], over=0.15)
    c.path([at(math.pi * j / 200) for j in range(201)], color="ink", width=1.0)
    for h, col in zip(HEIGHTS, COLORS):
        for part in (0.25, 0.5, 0.75):
            c.point(bead(h, part), color=col, r=1.5)
        c.point(bead(h, 0), color=col, r=3.0)
    c.point((0, 0), color="ink", r=2.0)
