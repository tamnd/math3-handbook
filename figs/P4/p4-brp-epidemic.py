"""P4, Chapter 8, fig:brp-epidemic. The final sizes of 10 000 Reed-Frost epidemics with n = 1000, for R_0 = 0.8 and 2.

Each epidemic starts with one infective person. The numpy seeds are 1 and 2. The program checks what the caption says
about the two groups for R_0 = 2.
"""

import numpy as np

from _brp import bar
from mhb.figlib import FULL, figure

N, RUNS, WIDE = 1000, 10000, 25


def final_sizes(r0, seed):
    rng = np.random.default_rng(seed)
    s, i = np.full(RUNS, N), np.ones(RUNS, dtype=np.int64)
    while i.any():
        i = rng.binomial(s, 1 - (1 - r0 / N) ** i)
        s = s - i
    return N + 1 - s


SMALL, LARGE = final_sizes(0.8, 1), final_sizes(2.0, 2)
low, high = LARGE[LARGE <= 100], LARGE[LARGE > 100]

if __name__ == "__main__":
    print("R0 = 0.8: largest", SMALL.max(), "above 100:", np.mean(SMALL > 100))
    print("R0 = 2: small group", len(low) / RUNS, "largest small", low.max(), "large group", high.min(), high.max(),
          "in 700 to 900:", np.mean((high >= 700) & (high <= 900)))

HISTS = [np.histogram(x, bins=np.arange(0, 1001, WIDE) + 0.5)[0] / RUNS for x in (SMALL, LARGE)]
assert abs(len(low) / RUNS - 0.2032) < 0.012 and low.max() <= 25 and high.min() > 600 and SMALL.max() == 167 and abs(HISTS[0][0] - 0.97) < 5e-3
assert np.mean((high >= 700) & (high <= 900)) > 0.99

ALT = ("Two histograms of final sizes from 0 to 1000. (a) For R_0 = 0.8 the first bar holds almost all epidemics, and "
       "a few low bars follow it. (b) For R_0 = 2 one bar at the left end has the height 0.2, then there is a wide "
       "gap, and a group of bars has its peak near 800.")


@figure("p4-brp-epidemic", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def epidemic(a, b):
    # the x axis is T/1000, with labels for T
    for p, h, top, ticks, col, name in ((a, HISTS[0], 1.0, [0.5, 1], "series1", "$R_0 = 0.8$"),
                                        (b, HISTS[1], 0.32, [0.1, 0.2, 0.3], "series2", "$R_0 = 2$")):
        p.axes(0, 1.0, 0, top, xlabel="T", ylabel="", xticks=[0.25, 0.5, 0.75, 1], xticklabels=["250", "500", "750", "1000"],
               yticks=ticks, over=0.1 if top == 1 else 0.05)
        for i, y in enumerate(h):
            if y > 0:
                bar(p, WIDE * i / N, WIDE * (i + 1) / N, float(y), col, k=0.5)
        p.caption = name
