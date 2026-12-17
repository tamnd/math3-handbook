"""N6, Chapter 3, fig:omeas-regularity. A set squeezed between a compact set and an open set.

The set E is the region inside the curve r = 1 + 0.25 cos(3 t) + 0.1 sin(5 t) in polar coordinates (light). The
compact set K inside it is the closed region inside r - 0.12 (dark), and the open set U is the region inside
r + 0.12, whose boundary is dashed. So K is inside E and E is inside U, and the measure of the ring U minus K is
the integral of ((r + 0.12)^2 - (r - 0.12)^2) / 2 = 0.24 r over t, which is 0.24 * 2 pi = 1.508, since the
cosine and sine terms integrate to 0. Making the gap 0.12 smaller makes U minus K as small as we like, which is what
regularity says for every Lebesgue measurable set.

The program checks the area of the ring with the shoelace formula, and that the three curves do not cross.
"""

import math

from mhb.figlib import FULL, figure

N = 720
TS = [2 * math.pi * k / N for k in range(N)]


def r(t):
    return 1 + 0.25 * math.cos(3 * t) + 0.1 * math.sin(5 * t)


def curve(d):
    return [((r(t) + d) * math.cos(t), (r(t) + d) * math.sin(t)) for t in TS]


def area(poly):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))) / 2


E, K, U = curve(0), curve(-0.12), curve(0.12)
RING = area(U) - area(K)
assert abs(RING - 0.24 * 2 * math.pi) < 1e-3, RING
assert min(r(t) for t in TS) - 0.12 > 0.4

ALT = ("A rounded three-lobed region E, drawn light. Inside it a smaller copy K of the same shape is dark, and "
       "around it a larger copy U is outlined by a dashed curve. K lies inside E and E inside U.")


@figure("n6-omeas-regularity", size=(FULL * 0.55, 2.2), alt=ALT)
def regularity(p):
    p.region(U, color="muted", k=0.93)
    p.path(U, color="ink", width=0.7, dash="dashed", closed=True)
    p.region(E, color="accent", k=0.8, edge="ink", width=0.6)
    p.region(K, color="accent", k=0.45)
    p.label((0.0, 0.0), "K", pos="center")
    t = -0.75
    inner = ((r(t) - 0.06) * math.cos(t), (r(t) - 0.06) * math.sin(t))
    outer = ((r(t) + 0.45) * math.cos(t), (r(t) + 0.45) * math.sin(t))
    p.segment(outer, inner, color="ink", width=0.5)
    p.label(outer, "E", pos="right", gap=2)
    p.label(((r(1.0) + 0.3) * math.cos(1.0), (r(1.0) + 0.3) * math.sin(1.0)), "U", pos="center")
