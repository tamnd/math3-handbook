"""G4, Chapter 10, fig:drc-star.

Two panels. (a) The open set r < R(phi) = 1.5 + 0.6 cos 5 phi in polar coordinates, star-shaped with respect to 0
since R > 0, with the segments from 0 to eight points. (b) The annulus 0.8 < r < 1.6 and the segment from 0 to the
point (1.2, 0.5), whose part with r < 0.8 lies outside the set.

The program checks that R > 0, that the set is not convex (the midpoint of two points of the boundary lies outside),
that the eight end points lie inside, and that the segment of (b) leaves the annulus.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TWO_PI = 2 * math.pi
PH = np.linspace(0, TWO_PI, 401)


def R(phi):
    return 1.5 + 0.6 * math.cos(5 * phi)


assert min(R(p) for p in PH) > 0.85


def inside(x, y):
    return math.hypot(x, y) < R(math.atan2(y, x))


P1, P2 = (R(0) * 0.999, 0.0), (R(2 * math.pi / 5) * 0.999 * math.cos(2 * math.pi / 5),
                               R(2 * math.pi / 5) * 0.999 * math.sin(2 * math.pi / 5))
assert inside(*P1) and inside(*P2) and not inside((P1[0] + P2[0]) / 2, (P1[1] + P2[1]) / 2)
ENDS = [(0.85 * R(p) * math.cos(p), 0.85 * R(p) * math.sin(p)) for p in np.linspace(0.3, 0.3 + TWO_PI, 9)[:-1]]
assert all(inside(*q) for q in ENDS)
Q = (1.2, 0.5)
assert 0.8 < math.hypot(*Q) < 1.6 and any(math.hypot(t * Q[0], t * Q[1]) < 0.8 for t in np.linspace(0, 1, 11))
ALT = ("Two panels. On the left, a five-pointed rounded star around a centre dot, with straight segments from "
       "the centre to eight points inside it. On the right, a ring between two circles, with a segment from the "
       "centre to a point of the ring, dashed where it crosses the hole.")


@figure("g4-drc-star", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def star(a, b):
    a.view(-2.2, 2.2, -2.2, 2.2)
    bd = [(R(p) * math.cos(p), R(p) * math.sin(p)) for p in PH]
    a.region(bd, color="series1")
    a.path(bd, color="ink", width=0.8, dash="dashed", closed=True)
    for q in ENDS:
        a.segment((0, 0), q, color="series2", width=0.7)
        a.point(q, r=1.2, color="series2")
    a.point((0, 0))
    m = 0.3 + math.pi / 8 + 5 * math.pi / 4
    a.label((0.32 * math.cos(m), 0.32 * math.sin(m)), "0", pos="center")
    b.view(-2.2, 2.2, -2.2, 2.2)
    outer = [(1.6 * math.cos(p), 1.6 * math.sin(p)) for p in PH]
    inner = [(0.8 * math.cos(p), 0.8 * math.sin(p)) for p in PH[::-1]]
    b.region(outer + inner, color="series1")
    b.path(outer, color="ink", width=0.8, dash="dashed", closed=True)
    b.path(inner, color="ink", width=0.8, dash="dashed", closed=True)
    t0 = 0.8 / math.hypot(*Q)
    b.segment((0, 0), (t0 * Q[0], t0 * Q[1]), color="muted", width=0.8, dash="dotted")
    b.segment((t0 * Q[0], t0 * Q[1]), Q, color="series2", width=0.8)
    b.point((0, 0), label="0", pos="below left", hollow=True)
    b.point(Q, r=1.4, color="series2")
