"""G16, Chapter 1, fig:slin-maslov. Two loops of lines in the plane and the values of rho.

The first loop is the line with the angle pi t, the second the line with the angle (5 pi/18) sin(2 pi t). For the line
with the angle a the value rho is e^{2ia}. The program follows both loops in 400 steps and asserts the indices 1 and 0.
"""

import math

import numpy as np

from mhb.figlib import figure, style

B = 5 * math.pi / 18


def full(t):
    return math.pi * t


def swing(t):
    return B * math.sin(2 * math.pi * t)


def index(angle, steps=400):
    z = np.array([np.exp(2j * angle(k / steps)) for k in range(steps + 1)])
    return np.sum(np.angle(z[1:] / z[:-1])) / (2 * math.pi)


assert abs(index(full) - 1) < 1e-9 and abs(index(swing)) < 1e-9

ALT = ("Four panels. In the first a line turns through four positions, and in the second four points run once round "
       "a circle. In the third a line swings to both sides of the horizontal, and in the fourth two double "
       "arrows on the circle join the point 0, 2, 4 at the right to the points 1 and 3.")


def direction(a, r=1.0):
    return r * math.cos(a), r * math.sin(a)


@figure("g16-slin-maslov", size=(5.3, 1.55), panels=4, alt=ALT)
def maslov(a, b, c, d):
    deg = math.degrees
    for p in (a, b, c, d):
        p.view(-1.42, 1.5, -1.42, 1.42)
    for p, lines in ((a, ((0, "0, 4"), (45, "1"), (90, "2"), (135, "3"))),
                     (c, ((0, "0, 2, 4"), (50, "1"), (-50, "3")))):
        for x, s in lines:
            e = direction(math.radians(x), 1.05)
            p.segment((-e[0], -e[1]), e, color="accent" if x == 0 else "ink", width=1.2 if x == 0 else 0.8)
            q = direction(math.radians(x), 1.05)
            p.label(q, s, pos="above" if x == 0 else x, size="footnotesize")
    a.arc((0, 0), 0.5, 4, 41, color="ink", arrow="->")
    c.arc((0, 0), 0.5, 4, 46, color="ink", arrow="->")
    c.arc((0, 0), 0.5, -46, -4, color="ink", arrow="<-")
    for p in (b, d):
        p.circle((0, 0), 1, color="muted", width=style.AXIS)
    b.arc((0, 0), 1, 6, 354, color="accent", width=1.2, arrow="->")
    top = 2 * deg(B)
    assert abs(top - 100) < 1e-9
    d.arc((0, 0), 1, 6, top - 5, color="accent", width=1.2, arrow="<->")
    d.arc((0, 0), 1, -top + 5, -6, color="accent", width=1.2, arrow="<->")
    for p, pts in ((b, ((0, "0, 4"), (90, "1"), (180, "2"), (270, "3"))),
                   (d, ((0, "0, 2, 4"), (top, "1"), (-top, "3")))):
        for x, s in pts:
            q = direction(math.radians(x))
            p.point(q, r=1.7)
            p.label(q, s, pos=x + 180, size="footnotesize", gap=4)
