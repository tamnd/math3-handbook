"""N2, Chapter 3, fig:cur-circle-arc.

(a) The unit circle with the arc from (1, 0) to (cos 2, sin 2), of length 2, an inscribed polygon of 4 sides on it
with corners at t = 0, 0.5, 1, 1.5, 2, and the radii to the two ends. (b) The regular hexagon and the regular 12-gon
inscribed in the unit circle.

The method: the program checks that the polygon of (a) is shorter than 2 (its length is 8 sin(1/4) = 1.979), and that
the perimeters 2n sin(pi/n) of the hexagon and the 12-gon are 6 and 6.212, below 2 pi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def c(t):
    return np.array([math.cos(t), math.sin(t)])


ARC = [c(t) for t in np.linspace(0, 2, 81)]
POLY = [c(t) for t in (0, 0.5, 1, 1.5, 2)]
PL = sum(np.linalg.norm(q - p) for p, q in zip(POLY, POLY[1:]))
assert abs(PL - 8 * math.sin(0.25)) < 1e-12 and PL < 2
HEX = [c(2 * math.pi * k / 6) for k in range(7)]
DOD = [c(2 * math.pi * k / 12) for k in range(13)]
per = {n: sum(np.linalg.norm(q - p) for p, q in zip(P, P[1:])) for n, P in ((6, HEX), (12, DOD))}
assert abs(per[6] - 6) < 1e-12 and abs(per[12] - 6.2117) < 1e-4 and per[12] < 2 * math.pi
ALT = ("Two panels. The first shows the unit circle with an arc drawn thick from the point (1, 0) counterclockwise "
       "to the point at parameter 2, in the upper left part; two radii join the centre to the ends of the arc, and a "
       "polygon of four short sides follows the arc. The label says the arc has length 2. The second shows the unit "
       "circle with an inscribed regular hexagon and an inscribed regular 12-gon, which lies closer to the circle.")


@figure("n2-circle-arc", size=(FULL * 0.85, 2.2), panels=2, alt=ALT)
def circle_arc(a, b):
    for k in (a, b):
        k.view(-1.3, 1.3, -1.3, 1.3)
        k.circle((0, 0), 1, color="muted", width=0.7)
        k.point((0, 0), r=1.2)
    a.segment((0, 0), (1, 0), color="muted", width=0.6)
    a.segment((0, 0), c(2), color="muted", width=0.6)
    a.path(POLY, color="ink", width=0.6)
    a.curve(ARC, width=1.6)
    a.point(c(0), "(1, 0)", pos="below right", size="small")
    a.point(c(2), r"(\cos 2, \sin 2)", pos="above left", size="small")
    a.label(c(1.0), r"\text{length } 2", pos="above right", color="accent", size="small")
    a.angle((0, 0), (1, 0), c(2), label="2", r=9)
    b.path(HEX, color="ink", width=0.8)
    b.path(DOD, color="accent", width=0.9)
    a.caption = "the arc of parameter 2"
    b.caption = "the hexagon and the 12-gon"
