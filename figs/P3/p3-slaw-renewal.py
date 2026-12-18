"""P3, Chapter 4, fig:slaw-renewal. Renewal counts with gamma lifetimes of shape 2 and mean 2.

Lifetimes come from Python's random.gammavariate(2, 1). Panel (a), seed 1: the count N_t for t <= 20 as a staircase,
with a tick on the time axis at each replacement time. Panel (b), seeds 1 to 5: the rate N_t / t on a grid of
log10 t from 0.5 to 5, with the line 1/mu = 0.5 dashed. The program checks that each rate at t = 10^5 is within
0.02 of 0.5, and that the staircase has at least five steps.
"""

import math
import random

from mhb.figlib import FULL, figure

T = 10 ** 5
TS = [10 ** (0.5 + i * 4.5 / 180) for i in range(181)]


def times(seed, tmax):
    rng = random.Random(seed)
    s, out = 0.0, []
    while True:
        s += rng.gammavariate(2, 1)
        if s > tmax:
            return out
        out.append(s)


STEPS = times(1, 20)
assert len(STEPS) >= 5
RATES = []
for seed in range(1, 6):
    r = times(seed, T)
    pts, j = [], 0
    for t in TS:
        while j < len(r) and r[j] <= t:
            j += 1
        pts.append((math.log10(t), j / t))
    RATES.append(pts)
    assert abs(pts[-1][1] - 0.5) < 0.02
YM = max(0.8, max(y for p in RATES for _, y in p))

ALT = (f"Two panels. (a) A staircase that rises by 1 at each of {len(STEPS)} replacement times between 0 and 20, "
       "with ticks at those times. (b) Five curves of the rate against log10 t from 0.5 to 5; they swing at first "
       "and close in on a dashed line at 0.5.")


@figure("p3-slaw-renewal", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def renewal(a, b):
    a.axes(0, 21, 0, len(STEPS) + 1, xlabel="t", ylabel="N_t", xticks=[5, 10, 15, 20],
           yticks=[5, 10] if len(STEPS) >= 10 else [5], origin=(0, 0), over=0.4)
    pts, k = [(0, 0)], 0
    for s in STEPS:
        pts += [(s, k), (s, k + 1)]
        k += 1
    pts.append((20, k))
    a.path(pts, color="series1", width=0.9)
    for s in STEPS:
        a.tick((s, 0), length=3.0, color="series2")
    a.caption = r"$N_t$ for $t \le 20$"
    b.axes(0.5, 5.2, 0, YM, xlabel=r"\log_{10} t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5],
           origin=(0.5, 0), over=0.05)
    b.segment((0.5, 0.5), (5.0, 0.5), color="ink", width=0.6, dash="dashed")
    for p in RATES:
        b.curve(p, color="series1", width=0.6)
    b.caption = r"$N_t / t$"
