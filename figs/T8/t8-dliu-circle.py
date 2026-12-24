"""T8, Chapter 3, fig:dliu-circle. A circle with radius 1 and a square with the same area.

The program checks that the side sqrt(pi) of the square is 1.7724... and that the two areas agree.
"""

from math import pi, sqrt

from mhb.figlib import figure, tint

SIDE = sqrt(pi)
assert 1.7724 < SIDE < 1.7725 and abs(SIDE**2 - pi * 1**2) < 1e-12

ALT = ("On the left a circle with a radius of length 1. On the right a square with the same area, whose side is labelled with the "
       "square root of pi.")


@figure("t8-dliu-circle", size=(2.9, 1.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.1, 3.6, -1.35, 1.1)
    c.circle((0, 0), 1, color="series1", width=1.0, fill=tint("series1", 0.85))
    c.segment((0, 0), (1, 0), width=0.8)
    c.point((0, 0))
    c.label((0.5, 0), "1", pos="above", size="small")
    x, h = 1.7, SIDE / 2
    c.path([(x, -h), (x + SIDE, -h), (x + SIDE, h), (x, h)], closed=True, color="series2", width=1.0, fill=tint("series2", 0.85))
    c.label((x + h, -h), r"\sqrt{\pi}", pos="below", size="small")
