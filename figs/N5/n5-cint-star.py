"""N5, Chapter 3, fig:cint-star.

A set that is star-shaped about c = 0 but not convex: the inside of the curve r = 1 + 0.35 cos 5 theta, with r
between 0.65 and 1.35. Each segment from c to a point of the set lies in the set.

The method: the program checks the range of r, checks that each ray from c meets the boundary once (r > 0), and
finds two points of the set whose midpoint lies outside, so the set is not convex.
"""

import math

from mhb.figlib import FULL, figure


def r(th):
    return 1 + 0.35 * math.cos(5 * th)


TH = [2 * math.pi * k / 1000 for k in range(1000)]
RS = [r(t) for t in TH]
assert abs(min(RS) - 0.65) < 1e-4 and abs(max(RS) - 1.35) < 1e-4 and min(RS) > 0


def pt(th, s=1.0):
    return (s * r(th) * math.cos(th), s * r(th) * math.sin(th))


def is_in(p):
    rho, th = math.hypot(*p), math.atan2(p[1], p[0])
    return rho < r(th)


P, Q = pt(0, 0.98), pt(2 * math.pi / 5, 0.98)
M = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
assert is_in(P) and is_in(Q) and not is_in(M)
ALT = ("A star-shaped region with five rounded arms around a centre c. Ten thin segments run from c to points of "
       "the boundary, one along each arm and one into each notch between the arms. A dashed segment joins the tips "
       "of two neighbouring arms and passes outside the region, so the region is not convex.")


@figure("n5-cint-star", size=(FULL * 0.55, 2.0), aspect="equal", alt=ALT)
def star(c):
    bd = [pt(t) for t in TH]
    c.region(bd, color="accent", k=0.85)
    c.curve(bd + [bd[0]])
    for k in range(10):
        q = pt(math.pi * k / 5, 0.97)
        c.segment((0, 0), q, color="muted", width=0.4)
    c.segment(P, Q, color="ink", width=0.5, dash="dashed")
    c.point((0, 0))
    c.label((0, 0), "c", pos="below right", halo=True)  # between the rays
    z = pt(math.pi / 5 + 0.25, 0.8)
    c.segment((0, 0), z, color="ink", width=0.8)
    c.point(z, "z", pos="above")
