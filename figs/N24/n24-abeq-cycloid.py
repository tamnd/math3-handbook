"""N24, Chapter 4, fig:abeq-cycloid. Three beads that start at rest at different heights on one arc of a cycloid.

The arc is x = -(a + sin a), y = 1 - cos a for 0 <= a <= pi, and its length from the lowest point is 4 sin(a/2). The
bead that starts at the height h has the height h cos^2(pi t / 2T) at the time t, and T does not depend on h. The
program checks this against the energy law with a difference quotient, in the unit of time with g = 1, T = pi.
"""

import math

from mhb.figlib import FULL, figure

STARTS = (2.0, 1.1, 0.4)
TIMES = (0.0, 1 / 3, 2 / 3, 1.0)
NAMES = (r"t = 0", r"t = \frac13 T", r"t = \frac23 T", r"t = T")


def spot(y):
    a = math.acos(1 - y)
    return -(a + math.sin(a)), y


def height(h, u):
    return h * math.cos(math.pi * u / 2) ** 2


def length(y):
    return 4 * math.sin(math.acos(max(-1.0, 1 - y)) / 2)


for _h in STARTS:
    for _u in (0.2, 0.5, 0.8):
        _d = 1e-5
        _v = (length(height(_h, _u - _d)) - length(height(_h, _u + _d))) / (2 * _d * math.pi)
        assert abs(_v ** 2 / 2 - (_h - height(_h, _u))) < 1e-6

ALT = ("Four pictures of the same arc, which falls from the upper left to a horizontal end on the lower right. In "
       "the first one three dots of different colours lie at three heights on the arc. In the second and third they "
       "are lower, each at the same fraction of its own start height. In the last one all three are at the lowest "
       "point.")


@figure("n24-abeq-cycloid", size=(FULL * 0.95, 1.2), panels=4, alt=ALT)
def cycloid(*cs):
    arc = [(-(a + math.sin(a)), 1 - math.cos(a)) for a in (math.pi * i / 80 for i in range(81))]
    for c, u, name in zip(cs, TIMES, NAMES):
        c.view(-3.35, 0.25, -0.22, 2.2)
        c.segment((-3.35, 0), (0.25, 0), color="muted", width=0.5)
        c.curve(arc, color="ink", width=1.0)
        for k, h in enumerate(STARTS):
            c.point(spot(height(h, u)), color=f"series{k + 1}", r=(3.6, 2.7, 1.7)[k])
        c.caption = f"${name}$"
