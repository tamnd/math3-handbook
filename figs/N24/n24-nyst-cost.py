"""N24, Chapter 12, fig:nyst-cost. The times of the double loop and of the fast multipole method with p = 20.

The numbers are the seconds of one run of examples/N24/multipole on one machine, the run of the table in Section 12.8 with a
further run for N = 64000. The program checks only the slopes.
"""

import math

from mhb.figlib import FULL, figure

DIRECT = {1000: 0.061, 4000: 0.991, 16000: 14.33}
FAST = {1000: 0.025, 4000: 0.111, 16000: 0.475, 64000: 2.43}


def slope(d):
    n = sorted(d)
    return math.log(d[n[-1]] / d[n[0]]) / math.log(n[-1] / n[0])


assert abs(slope(DIRECT) - 2) < 0.05 and abs(slope(FAST) - 1) < 0.12

ALT = ("Dots in a picture with two logarithmic scales, N from 1000 to 64000 and the time from 0.01 to 100 seconds. The three "
       "dots of the double loop lie on a dashed line with the slope 2, from 0.06 to 14 seconds. The four dots of the fast "
       "method lie on a dashed line with the slope 1, from 0.025 to 2.4 seconds.")


@figure("n24-nyst-cost", size=(FULL * 0.62, 2.6), aspect="auto", alt=ALT)
def cost(c):
    x = [1000, 4000, 16000, 64000]
    c.axes(2.75, 5.0, -2, 2, xlabel="N", ylabel="", xticks=[math.log10(v) for v in x],
           xticklabels=["1000", "4000", r"16\,000", r"64\,000"], yticks=[-2, -1, 0, 1, 2],
           yticklabels=[".01", ".1", "1", "10", r"100\,\text{s}"], over=0.12, zero="", origin=(2.75, -2))
    for d, col, s, ends in ((DIRECT, "series1", 2, (2.85, 4.65)), (FAST, "series2", 1, (2.85, 4.95))):
        b = sum(math.log10(v) - s * math.log10(n) for n, v in d.items()) / len(d)
        c.segment((ends[0], b + s * ends[0]), (ends[1], b + s * ends[1]), color="muted", width=0.7, dash="dashed")
        c.points([(math.log10(n), math.log10(v)) for n, v in d.items()], color=col, r=2.1)
    c.text((math.log10(4000), math.log10(DIRECT[4000])), "double loop", pos="above left", size="footnotesize",
           color="series1", gap=5)
    c.text((math.log10(16000), math.log10(FAST[16000])), "fast method", pos="below right", size="footnotesize",
           color="series2", gap=5)
