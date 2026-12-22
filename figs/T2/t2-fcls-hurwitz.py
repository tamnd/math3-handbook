"""T2, Chapter 6, fig:fcls-hurwitz. Discs around the integers of Q(sqrt -5) and around their halves.

The program tests a fine net of one cell. The discs of radius 1 around the integers leave points free, for example the
center of the cell, and with the discs of radius 1/2 around the halves no point is free.
"""

import math

from mhb.figlib import FULL, figure, tint

H = math.sqrt(5)
R = range(-6, 7)
WHOLE = [(a, b * H) for a in R for b in R]
HALVES = [(a / 2, b * H / 2) for a in R for b in R if a % 2 or b % 2]
NET = [(i / 60, j * H / 134) for i in range(61) for j in range(135)]


def covered(p, discs, r):
    return any(math.dist(p, q) < r for q in discs)


FREE = [p for p in NET if not covered(p, WHOLE, 1)]
assert (0.0, H * 67 / 134) in FREE and 0.05 < len(FREE) / len(NET) < 0.3
assert all(covered(p, HALVES, 0.5) for p in FREE)

ALT = ("Two panels with rows of dots at the distance 2.24. Left, the discs of radius 1 around the dots overlap in each "
       "row, and a wavy white band is left free between two rows. Right, small discs of radius 1/2 around the "
       "midpoints between the rows cover this band.")
X0, X1, Y0, Y1 = -1.6, 2.6, -0.75, 3.0


@figure("t2-fcls-hurwitz", size=(FULL * 0.85, 2.3), panels=2, alt=ALT)
def plot(*cs):
    for k, c in enumerate(cs):
        c.view(X0, X1, Y0, Y1)
        big = [p for p in WHOLE if X0 - 1 < p[0] < X1 + 1 and Y0 - 1 < p[1] < Y1 + 1]
        small = [p for p in HALVES if X0 - 0.5 < p[0] < X1 + 0.5 and Y0 - 0.5 < p[1] < Y1 + 0.5]
        for p in big:
            c.circle(p, 1, color=None, fill=tint("accent", 0.85), layer=0)
        if k:
            for p in small:
                if round(p[1] / (H / 2)) % 2:
                    c.circle(p, 0.5, color=None, fill=tint("accent", 0.6), layer=0)
        for p in big:
            c.circle(p, 1, color="muted", width=0.4)
        if k:
            for p in small:
                if round(p[1] / (H / 2)) % 2:
                    c.circle(p, 0.5, color="accent", width=0.7)
        for p in big:
            if X0 < p[0] < X1 and Y0 < p[1] < Y1:
                c.point(p, color="ink", r=1.7)
        if k:
            for p in small:
                if X0 < p[0] < X1 and Y0 < p[1] < Y1 and round(p[1] / (H / 2)) % 2:
                    c.point(p, color="accent", r=1.4)
        c.caption = ("$t = 1$", "$t = 1$ and $t = 2$")[k]
