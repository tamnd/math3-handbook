"""D12, Chapter 3, fig:dac-closest-pair. One step of the closest pair method on 24 points.

The 24 points (seed 7, uniform in a 10 by 6 box) are split by the vertical line through the median x. The closest
pairs of the two halves give delta = min(delta_L, delta_R). The strip holds the points within delta of the line. Over
one point p of the strip stands the rectangle of width 2 delta and height delta, cut into eight squares of side
delta/2. The method: the program finds delta_L, delta_R and the answer by brute force; it checks that the closest pair
of all points crosses the line (so the strip is needed), that each of the eight squares holds at most one point, and
that p has at most seven later points of the strip within delta in y.
"""

import itertools
import math
import random

from mhb.figlib import FULL, figure, style, tint

rnd = random.Random(7)


def make():
    while True:
        pts = sorted((rnd.uniform(0, 10), rnd.uniform(0, 6)) for _ in range(24))
        L, R = pts[:12], pts[12:]
        xm = (L[-1][0] + R[0][0]) / 2

        def best(ps):
            return min(itertools.combinations(ps, 2), key=lambda pq: math.dist(*pq))

        bl, br, ba = best(L), best(R), best(pts)
        d = min(math.dist(*bl), math.dist(*br))
        crossing = (ba[0] in L) != (ba[1] in L)
        strip = [p for p in pts if abs(p[0] - xm) < d]
        if crossing and 1.0 < d < 1.8 and len(strip) >= 4:
            return pts, xm, bl, br, ba, d, strip


PTS, XM, BL, BR, BA, D, STRIP = make()
assert math.dist(*BA) < D
STRIP.sort(key=lambda p: p[1])
P0 = min(BA, key=lambda p: p[1])
i0 = STRIP.index(P0)
later = [q for q in STRIP[i0 + 1:] if q[1] - P0[1] < D]
assert len(later) <= 7
for i in range(4):
    for j in range(2):
        x0, y0 = XM - D + i * D / 2, P0[1] + j * D / 2
        inside = [p for p in PTS if x0 <= p[0] < x0 + D / 2 and y0 <= p[1] < y0 + D / 2]
        assert len(inside) <= 1, (i, j, inside)

ALT = ("Twenty-four dots in a box, cut by a vertical line into a left and a right half of twelve dots each. In each "
       "half a short segment joins its closest pair. A shaded band of width 2 delta runs along the line. Over the "
       "lower point of the closest pair, a rectangle of width 2 delta and height delta is cut into eight small squares; "
       "the closest pair of all points crosses the line inside this rectangle.")


@figure("d12-dac-closest-pair", size=(FULL * 0.85, 2.7), alt=ALT)
def closest(c):
    c.polygon([(XM - D, -0.3), (XM + D, -0.3), (XM + D, 6.3), (XM - D, 6.3)], color=None,
              fill=tint("accent", 0.88))
    c.segment((XM, -0.3), (XM, 6.3), color="ink", width=style.CTRL, dash="dashed")
    y0 = P0[1]
    for i in range(5):
        x = XM - D + i * D / 2
        c.segment((x, y0), (x, y0 + D), color="accent", width=style.CTRL)
    for j in range(3):
        c.segment((XM - D, y0 + j * D / 2), (XM + D, y0 + j * D / 2), color="accent", width=style.CTRL)
    for pq in (BL, BR):
        c.segment(*pq, color="ink", width=style.VECTOR)
    c.segment(*BA, color="accent", width=style.CURVE)
    for p in PTS:
        c.point(p, color="accent" if p in BA else "ink", r=1.9)
    c.label((XM, 6.3), r"x = x_m", pos="above", size="footnotesize", gap=2)
    c.label((XM, -0.3), r"\text{strip of width } 2\delta", pos="below", size="footnotesize", gap=2)
    mid_l = ((BL[0][0] + BL[1][0]) / 2, (BL[0][1] + BL[1][1]) / 2)
    mid_r = ((BR[0][0] + BR[1][0]) / 2, (BR[0][1] + BR[1][1]) / 2)
    c.label(mid_l, r"\delta_L", pos="left", size="footnotesize", gap=4)
    c.label(mid_r, r"\delta_R", pos="above", size="footnotesize", gap=3)
    c.label(P0, "p", pos="below left", size="footnotesize", color="accent", gap=2)
