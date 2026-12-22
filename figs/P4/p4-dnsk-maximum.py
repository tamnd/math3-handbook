"""P4, Chapter 13, fig:dnsk-maximum. The maximum of 20000 rescaled walks with exponential steps.

Seed 6, first n = 10 and then n = 1000, in portions of 1000 walks. The program checks the bars for n = 1000 against
the law of |B_1| and the height of the first bar for n = 10.
"""

import math

import numpy as np
from _dnsk import bars, expo, phi, rescaled

from mhb.figlib import FULL, figure

RUNS, END, BIN = 20000, 3.2, 0.1
rng = np.random.default_rng(6)
HIST = []
for n in (10, 1000):
    m = np.concatenate([rescaled(expo(rng, (1000, n))).max(axis=1) for _ in range(RUNS // 1000)])
    HIST.append(np.histogram(m, bins=round(END / BIN), range=(0, END))[0] / RUNS / BIN)
assert HIST[0][0] > 2 * 2 * phi(0) and HIST[1][0] < 1.3
for i in range(1, 32):
    p = math.erf((i + 1) * BIN / math.sqrt(2)) - math.erf(i * BIN / math.sqrt(2))
    assert abs(HIST[1][i] * BIN - p) < 0.007

ALT = ("Two histograms from 0 to 3.2, each with the falling half of a bell curve. In panel a the first bar goes out of "
       "the panel at the top, and most of the next bars are lower than the curve. In panel b the first bar is a little "
       "too high and the others follow the curve.")


@figure("p4-dnsk-maximum", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def maximum(a, b):
    for c, hist, col, n in ((a, HIST[0], "series2", 10), (b, HIST[1], "series1", 1000)):
        c.axes(0, END, 0, 1.3, xlabel="m", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], over=0.1)
        bars(c, 0, BIN, [min(1.3, float(v)) for v in hist], col, 0.7)
        c.curve([(x / 20, 2 * phi(x / 20)) for x in range(65)], color="ink", width=0.9)
        c.caption = f"n = {n}"
