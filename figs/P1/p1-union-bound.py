"""P1, Chapter 1, fig:ps-union-bound. Three overlapping events and the union bound.

The sample space is the unit square with probability equal to area. The events A1, A2, A3 are discs. Panel (a)
shades their union. Panel (b) stacks P(A1), P(A2), P(A3) in one bar and puts P(A1 ∪ A2 ∪ A3) beside it: the stack
is higher, because it counts the overlaps more than once. The areas come from a fine grid of 600 x 600 points.
"""

import math

from mhb.figlib import FILL, FULL, figure, tint

DISCS = [((0.36, 0.58), 0.24), ((0.62, 0.62), 0.22), ((0.5, 0.36), 0.2)]
N = 600
cnt = [0, 0, 0]
union = 0
for i in range(N):
    for j in range(N):
        x, y = (i + 0.5) / N, (j + 0.5) / N
        hit = [(x - c[0]) ** 2 + (y - c[1]) ** 2 <= r * r for c, r in DISCS]
        for k in range(3):
            cnt[k] += hit[k]
        union += any(hit)
P = [k / N ** 2 for k in cnt]
PU = union / N ** 2
assert all(abs(P[k] - math.pi * DISCS[k][1] ** 2) < 0.002 for k in range(3))
assert PU < sum(P)

ALT = ("Two panels. (a) The unit square with three overlapping discs A1, A2, A3; their union is shaded. (b) Two "
       "bars: the left bar stacks the three probabilities of the discs and reaches about 0.46; the right bar is "
       "the probability of the union, about 0.35.")


@figure("p1-union-bound", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def ub(a, b):
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    for (c, r) in DISCS:
        a.circle(c, r, color=None, fill=tint("accent", 0.8), layer=FILL)
    for (c, r) in DISCS:
        a.circle(c, r, color="ink", width=0.6)
    a.label((0.24, 0.68), "A_1", pos="center", size="footnotesize")
    a.label((0.72, 0.68), "A_2", pos="center", size="footnotesize")
    a.label((0.5, 0.25), "A_3", pos="center", size="footnotesize")
    a.label((1, 1), r"\Omega", pos="above right", gap=2)
    a.caption = "the union, shaded"
    H = 2.2  # height scale of the bars
    y = 0
    for k in range(3):
        h = P[k] * H
        b.polygon([(0, y), (0.5, y), (0.5, y + h), (0, y + h)], fill=tint("accent", 0.85 - 0.15 * k), color="ink",
                  width=0.5)
        b.label((0.25, y + h / 2), rf"\mathbb{{P}}(A_{k + 1})", pos="center", size="scriptsize")
        y += h
    b.polygon([(1.0, 0), (1.5, 0), (1.5, PU * H), (1.0, PU * H)], fill=tint("accent", 0.6), color="accent",
              width=0.8)
    b.segment((-0.15, 0), (1.75, 0), color="ink", width=0.5)
    b.label((0.25, y), f"{sum(P):.2f}", pos="above", size="footnotesize")
    b.label((1.25, PU * H), f"{PU:.2f}", pos="above", size="footnotesize")
    b.label((0.25, 0), r"\text{sum}", pos="below", size="footnotesize")
    b.label((1.25, 0), r"\text{union}", pos="below", size="footnotesize")
    b.caption = "the sum bounds the union"
