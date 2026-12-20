"""P3, Chapter 12, fig:mkv-inspection. The gap of a Poisson process that covers a fixed time.

Panel (a) draws the arrivals of one process of rate 1 on [0, 20] by numpy seed 15, with the gap that covers
t = 10 marked. Panel (b) draws, by numpy seed 6, a histogram of the length of the covering gap in 100000 runs, with bins of width 0.25,
against the density x e^{-x} and the density e^{-x} of a typical gap. The program checks that the mean covering
gap is within 0.02 of 2 and that each bin height is within 0.02 of the density at the middle of the bin.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(6)
TT = 10.0


def cover(g=rng):
    t = np.cumsum(g.exponential(1.0, 60))
    assert t[-1] > 2 * TT
    j = np.searchsorted(t, TT)
    return t, (t[j - 1] if j > 0 else 0.0), t[j]


T1, L1, R1 = cover(np.random.default_rng(15))
assert R1 - L1 > 3
LEN = np.empty(100000)
for i in range(len(LEN)):
    _, lo, hi = cover()
    LEN[i] = hi - lo
W = 0.25
EDGES = np.arange(0, 8 + W / 2, W)
COUNT, _ = np.histogram(LEN, bins=EDGES)
HEIGHT = COUNT / (len(LEN) * W)
MID = EDGES[:-1] + W / 2
assert abs(LEN.mean() - 2) < 0.02 and np.abs(HEIGHT - MID * np.exp(-MID)).max() < 0.02

ALT = ("Two panels. (a) Dots for arrival times on a line from 0 to 20, with the gap around the time 10 drawn "
       "thick; it is longer than most gaps. (b) A histogram of the length of that gap, which rises from 0, "
       "peaks near 1 and decays, on the curve x e^{-x}, with the decreasing curve e^{-x} for comparison.")

X = np.linspace(0, 8, 161)


@figure("p3-mkv-inspection", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def inspection(a, b):
    a.view(-0.5, 21.5, -1.5, 1.5)
    a.segment((0, 0), (20, 0), color="muted", width=0.4)
    a.segment((float(L1), 0), (float(R1), 0), color="series2", width=2.0)
    for s in T1[T1 <= 20]:
        a.point((float(s), 0), color="series1", r=1.6)
    a.segment((TT, -0.5), (TT, 0.5), color="ink", width=0.6, dash="dashed")
    a.label((TT, 0.5), r"t = 10", pos="above", size="scriptsize")
    for x in (0, 5, 15, 20):
        a.label((x, -0.2), rf"{x}", pos="below", size="scriptsize")
    a.caption = r"one path, the gap that covers $t$"
    b.axes(0, 8, 0, 1, xlabel="x", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.5, 1], over=0.1)
    for j, h in enumerate(HEIGHT):
        b.region([(EDGES[j], 0), (EDGES[j + 1], 0), (EDGES[j + 1], float(h)), (EDGES[j], float(h))],
                 color="series1", edge="series1", width=0.3)
    b.curve(list(zip(X.tolist(), (X * np.exp(-X)).tolist())), color="series2", width=1.0)
    b.curve(list(zip(X.tolist(), np.exp(-X).tolist())), color="ink", width=0.8, dash="dashed")
    b.label((1.6, 0.36), r"x e^{-x}", pos="above right", size="scriptsize", color="series2")
    b.label((0.35, 0.75), r"e^{-x}", pos="right", size="scriptsize")
    b.caption = r"the covering gap in $100\,000$ runs"
