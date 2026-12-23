"""P8, Chapter 4, fig:tcd-increasing. A longest increasing chain of random points, and the law of its length.

Panel (a) draws 200 uniform points of the square with a fixed seed and one longest increasing chain, found by dynamic
programming and checked against patience sorting. Panel (b) is the histogram of L_n in 2000 samples with n = 10^4, and
below the axis the interval from the median - 58.1 to the median + 67.5 of the corollary. The program checks the median,
the standard deviation, the quantiles and the three ratios sd / n^(1/6) that the text gives.
"""

import math
from bisect import bisect_left

import numpy as np

from mhb.figlib import FULL, figure


def length(a):
    tops = []
    for v in a:
        j = bisect_left(tops, v)
        if j == len(tops):
            tops.append(v)
        else:
            tops[j] = v
    return len(tops)


rng = np.random.default_rng(3)
PTS = rng.random((200, 2))
PTS = PTS[PTS[:, 0].argsort()]
best, back = np.ones(200, dtype=int), [-1] * 200
for i in range(200):
    for j in range(i):
        if PTS[j, 1] < PTS[i, 1] and best[j] + 1 > best[i]:
            best[i], back[i] = best[j] + 1, j
i = int(best.argmax())
CHAIN = []
while i >= 0:
    CHAIN.append(tuple(PTS[i]))
    i = back[i]
CHAIN.reverse()
assert len(CHAIN) == length(PTS[:, 1]) == best.max()
assert all(p[0] < q[0] and p[1] < q[1] for p, q in zip(CHAIN, CHAIN[1:]))

RUNS = 2000
SAMPLE = {}
for n in (100, 1000, 10_000):
    gen = np.random.default_rng(1)
    SAMPLE[n] = np.array([length(gen.random(n).tolist()) for _ in range(RUNS)])
LAST = np.sort(SAMPLE[10_000])
M = int(np.median(LAST))
assert len(CHAIN) == 25 and M == np.median(LAST) == 192 and math.isclose(LAST.std(), 4.0, abs_tol=0.05)
assert np.mean((LAST >= 185) & (LAST <= 201)) >= 0.95 and 180 < LAST[0] and LAST[-1] < 212
for n, want in ((100, 0.74), (1000, 0.85), (10_000, 0.87)):
    assert math.isclose(SAMPLE[n].std() / n ** (1 / 6), want, abs_tol=5e-3)
UP = (math.log(80) + math.sqrt(math.log(80) ** 2 + math.log(80) * M)) * 2
DOWN = 2 * math.sqrt(M * math.log(80))
assert math.isclose(2 * math.exp(-(UP**2) / (4 * (M + UP))), 0.025)
assert math.isclose(2 * math.exp(-(DOWN**2) / (4 * M)), 0.025)
assert math.isclose(UP, 67.4, abs_tol=0.05) and math.isclose(DOWN, 58.0, abs_tol=0.05)

ALT = ("Two panels. (a) 200 dots in a square and a rising chain of larger dots, joined by a line from the lower left "
       "to the upper right. (b) A narrow histogram around 192 on an axis from 120 to 270. A bar below the axis goes from "
       "134 to 259 and has a dot at 192.")


@figure("p8-tcd-increasing", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.6), alt=ALT)
def increasing(a, b):
    a.view(-0.02, 1.02, -0.02, 1.02)
    for p, q in (((0, 0), (1, 0)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 1))):
        a.segment(p, q, color="muted", width=0.5)
    for p in PTS:
        a.point(tuple(p), color="muted", r=0.6)
    a.curve(CHAIN, color="accent", width=0.9)
    for p in CHAIN:
        a.point(p, color="accent", r=1.2)
    top = max(np.bincount(LAST))
    b.axes(120, 270, 0, top * 1.12, xlabel="L_n", ylabel="", xticks=[150, 200, 250], yticks=[], origin=(120, 0), over=0.04)
    for v in range(LAST[0], LAST[-1] + 1):
        h = int((LAST == v).sum())
        if h:
            b.region([(v - 0.5, 0), (v + 0.5, 0), (v + 0.5, h), (v - 0.5, h)], color="accent")
    y = -0.24 * top
    b.segment((M - DOWN, y), (M + UP, y), color="ink", width=1.6)
    b.point((M, y), r=1.6)
    a.caption = "a longest chain"
    b.caption = "$n = 10^4$"
