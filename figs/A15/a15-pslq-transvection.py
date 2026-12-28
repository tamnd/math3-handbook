"""A15, Chapter 8, fig:pslq-transvection. The transvection u_12(1) of the plane over F_5: (x, y) goes to (x + y, y)."""

from math import pi, sin

from mhb.figlib import WIDE, figure

P = 5


def move(v):
    return ((v[0] + v[1]) % P, v[1])


assert [move((0, y)) for y in range(P)] == [(y, y) for y in range(P)] and all(move((x, 0)) == (x, 0) for x in range(P))
ALT = ("A square of five times five points with the coordinates x and y from 0 to 4. In the row y = 0 the points lie on a thick line, and no arrow starts there. "
       "In the rows y = 1, 2, 3, 4 an arc with an arrow leads from the point with x = 0 to the point with x = y. At the right end of the rows are the numbers +0, +1, +2, +3, +4.")


@figure("a15-pslq-transvection", size=(WIDE * 0.86, 2.75), alt=ALT)
def transvection(c):
    c.segment((-0.35, 0), (P - 1 + 0.35, 0), color="accent", width=2.0)
    for x in range(P):
        for y in range(P):
            c.point((x, 0.95 * y), r=2.6)
        c.label((x, -0.42), str(x), pos="center", size="small", color="muted")
    for y in range(P):
        c.label((-0.6, 0.95 * y), str(y), pos="center", size="small", color="muted")
        c.label((P - 0.25, 0.95 * y), f"+{y}", pos="center", size="small", color="accent")
        if y:
            c.path([(0.09 + t * (y - 0.18), 0.95 * y + 0.08 + 0.4 * sin(pi * t)) for t in (k / 30 for k in range(31))], color="accent", width=1.0, arrow="->")
    c.label((P - 0.25, -0.42), "x", pos="center", size="small", color="muted")
    c.label((-0.6, 0.95 * P - 0.3), "y", pos="center", size="small", color="muted")
