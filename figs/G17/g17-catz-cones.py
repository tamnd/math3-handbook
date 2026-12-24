"""G17, Chapter 9, fig:catz-cones.

Cones with the total angles 3 pi/2, 2 pi and 5 pi/2, cut open and laid into the plane. Two points p and q have the
distance 1 from the apex. The program checks the lengths of the geodesics between them.
"""

import cmath
import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R = 1.3


def at(deg, r=1.0):
    return r * cmath.exp(1j * math.radians(deg))


def sector(a, b, o=0j, n=60):
    return [o] + [o + at(a + (b - a) * i / n, R) for i in range(n + 1)]


CHORD = 2 * math.sin(3 * math.pi / 8)
# (a) the sector from -45 to 225 degrees; the angles between p and q are 135 degrees on both sides
PA, QA = at(22.5), at(157.5)
assert math.isclose(abs(PA - QA), CHORD) and round(CHORD, 3) == 1.848
CUT = math.cos(math.radians(67.5))     # where the second geodesic meets the cut
ONE, TWO = at(-45, CUT), at(225, CUT)
assert math.isclose(abs(PA - ONE) + abs(TWO - QA), CHORD)
assert math.isclose(abs(PA - ONE), math.sin(math.radians(67.5)))
# (c) the angles between p and q are 220 and 230 degrees, both larger than pi
PC, QC = at(-20), at(200)
assert 220 + (360 - 220) + 90 == 450 and 450 - 220 > 180
OFF = complex(1.75, -0.55)             # the apex of the fifth quarter
ALT = ("Three discs cut open along a line from the centre. (a) Three quarters of a disc. One straight line joins p and "
       "q above the centre, and a second one runs from p to one edge of the gap and from the other edge to q. (b) A "
       "whole disc with one straight line from p to q. (c) A whole disc and a fifth quarter beside it. The line from p "
       "to q has a corner at the centre.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-catz-cones", size=(FULL, 1.95), panels=3, share=True, ratios=(2.75, 2.75, 4.6), alt=ALT)
def cones(a, b, c):
    a.view(-1.4, 1.4, -1.5, 1.5)
    b.view(-1.4, 1.4, -1.5, 1.5)
    c.view(-1.4, 3.3, -1.5, 1.5)
    for panel, lo, hi, first in ((a, -45, 225, 45), (b, -90, 270, 0), (c, -90, 270, 0)):
        panel.path(xy(sector(lo, hi)), color=None, closed=True, fill=tint("muted", 0.88))
        panel.path(xy(sector(lo, hi)[1:]), color="muted", width=0.6)
        for t in range(first, hi, 90):
            panel.path(xy([0j, at(t, R)]), color="muted", width=0.4)
    a.path(xy([0j, at(-45, R)]), color="ink", width=1.2)
    a.path(xy([0j, at(225, R)]), color="ink", width=1.2)
    b.path(xy([0j, at(-90, R)]), color="ink", width=1.2)
    c.path(xy([0j, at(-90, R)]), color="ink", width=1.2)
    c.path(xy(sector(-45, 45, OFF)), color=None, closed=True, fill=tint("muted", 0.88))
    c.path(xy(sector(-45, 45, OFF)[1:]), color="muted", width=0.6)
    for t, name, pos in ((-45, "s", "below left"), (45, "t", "above left")):
        c.path(xy([OFF, OFF + at(t, R)]), color="ink", width=1.2)
        z = OFF + at(t, 0.62 * R)
        c.label((z.real, z.imag), name, pos=pos)
    a.label(xy([at(-45, 0.8 * R)])[0], "s", pos="below left")
    a.label(xy([at(225, 0.8 * R)])[0], "s", pos="below right")
    c.label(xy([at(-90, 0.68 * R)])[0], "s", pos="left")
    c.label(xy([at(-90, 0.68 * R)])[0], "t", pos="right")
    a.path(xy([PA, QA]), color="accent", width=1.8)
    a.path(xy([PA, ONE]), color="accent", width=1.8)
    a.path(xy([TWO, QA]), color="accent", width=1.8)
    b.path(xy([PA, QA]), color="accent", width=1.8)
    c.path(xy([PC, 0j, QC]), color="accent", width=1.8)
    for panel, p, q in ((a, PA, QA), (b, PA, QA), (c, PC, QC)):
        up = "above" if panel is not c else "below"
        panel.point((p.real, p.imag), "p", pos=up, r=1.8)
        panel.point((q.real, q.imag), "q", pos=up, r=1.8)
        panel.point((0, 0), r=1.8)
    a.caption = r"$\frac{3\pi}{2}$"
    b.caption = r"$2\pi$"
    c.caption = r"$\frac{5\pi}{2}$"
