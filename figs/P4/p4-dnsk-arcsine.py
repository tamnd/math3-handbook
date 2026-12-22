"""P4, Chapter 13, fig:dnsk-arcsine. The part of positive values in 20000 walks with 500 steps.

Seed 9, first the steps +1, -1 and then the steps E - 1, in portions of 1000 walks. The program checks the inner
classes against the arcsine law.
"""

import math

import numpy as np
from _dnsk import bars, coin, expo

from mhb.figlib import FULL, figure

RUNS, N, CLASSES = 20000, 500, 20
rng = np.random.default_rng(9)
HIST = []
for step in (coin, expo):
    f = np.concatenate([(np.cumsum(step(rng, (1000, N)), axis=1) > 0).mean(axis=1) for _ in range(RUNS // 1000)])
    HIST.append(np.histogram(f, bins=CLASSES, range=(0, 1))[0] / RUNS)


def law(s):
    return 2 / math.pi * math.asin(math.sqrt(s))


for h in HIST:
    for i in range(1, CLASSES - 1):
        p = law((i + 1) / CLASSES) - law(i / CLASSES)
        assert abs(h[i] - p) < 0.011
    assert h.argmax() in (0, CLASSES - 1) and h.max() * CLASSES < 3.9

ALT = ("Two histograms on the range from 0 to 1. In both the bars at the two ends are the highest, and the bars in the "
       "middle are low and nearly flat. The same smooth curve in the form of a U is drawn in both, and the bars follow "
       "it.")


@figure("p4-dnsk-arcsine", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def arcsine(a, b):
    s0 = 0.0068
    u = [(s, 1 / (math.pi * math.sqrt(s * (1 - s)))) for s in
         (0.5 - math.cos(math.pi * k / 80) * (0.5 - s0) for k in range(81))]
    for c, h, col in ((a, HIST[0], "series1"), (b, HIST[1], "series2")):
        c.axes(0, 1, 0, 3.9, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.06)
        bars(c, 0, 1 / CLASSES, [float(v) * CLASSES for v in h], col, 0.7)
        c.curve(u, color="ink", width=0.9)
    a.caption = r"steps $\pm 1$"
    b.caption = "steps E - 1"
