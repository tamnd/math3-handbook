"""P8, Chapter 12, fig:gnc-opening. The cost of each point t_k and the cost of all points at once.

The points are t_k = a_k e_k with a_k = 1 / sqrt(1 + log k), k <= n, and log2 log2 n = 12. T_0 holds t_n, and T_m holds
t_n and the first 2^(2^m) - 1 points. A point with 2^(2^(m-1)) <= k < 2^(2^m) is reached at the level m, so its sum has
the terms of the levels 0, ..., m - 1. The program checks that all sums are below 5.8, and that the partial sums of the
largest terms pass 5.8 at the level 5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LAST = 7


def length(x):
    """The length a_k for x = log2 log2 k."""
    return 1 / math.sqrt(1 + 2.0**x * math.log(2))


END = length(12)


def far(x):
    """The distance from t_k to t_n."""
    return math.hypot(length(x), END)


def cost(x):
    return sum(2 ** (j / 2) for j in range(int(x) + 1)) * far(x)


PIECES = [[(float(x), cost(float(x))) for x in np.linspace(m, m + 1 - 1e-9, 40)] for m in range(LAST)]
assert max(v for p in PIECES for _, v in p) < 5.8
assert all(math.isclose(p[0][1], sum(2 ** (j / 2) for j in range(m + 1)) * far(m)) for m, p in enumerate(PIECES))
LARGEST = [math.hypot(1, END)] + [2 ** (m / 2) * far(m) for m in range(1, LAST)]
TOTAL = np.cumsum(LARGEST).tolist()
assert min(LARGEST) > 0.69 and TOTAL[4] < 5.8 < TOTAL[5]

ALT = ("(a) A curve that falls from 0.77 to 0.1 over the axis from 0 to 7. Dashed vertical lines at 1 to 6 cut the area "
       "into strips with the numbers 1 to 7. (b) A solid saw-tooth line stays below a dashed line at 5.8. Dots rise "
       "almost on a straight line and cross the dashed line between 4 and 5.")


@figure("p8-gnc-opening", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, LAST, 0, 1, xlabel="", ylabel="", xticks=[1, 3, 5], yticks=[0.5, 1], over=0.05)
    for m in range(1, LAST):
        a.segment((m, 0), (m, 0.86), color="muted", width=0.6, dash="dashed")
    for m in range(1, LAST + 1):
        a.label((m - 0.5, 0.86), str(m), pos="above", size="footnotesize")
    a.curve([(float(x), length(float(x))) for x in np.linspace(0, LAST, 120)], color="accent", width=1.3)
    a.caption = "the lengths"
    b.axes(0, LAST, 0, 8, xlabel="", ylabel="", xticks=[1, 3, 5], yticks=[2, 4, 6, 8], over=0.3)
    b.segment((0, 5.8), (LAST, 5.8), color="ink", width=0.8, dash="dashed")
    for p in PIECES:
        b.curve(p, color="accent", width=1.3)
    for m, v in enumerate(TOTAL):
        b.point((m, v), color="ink", r=1.6)
    b.caption = "the two sums"
