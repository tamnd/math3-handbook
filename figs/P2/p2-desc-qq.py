"""P2, Chapter 1, fig:desc-qq (07-desc-qq.md). Three normal quantile-quantile plots.

Each panel plots the points (Phi^{-1}((k - 1/2)/n), x_(k)) and the line through the quartile points
(Phi^{-1}(1/4), Q1) and (Phi^{-1}(3/4), Q3), where Q1 and Q3 are the medians of the lower and the upper half (the
school rule). (a) 50 standard normal values, (b) 50 exponential values with rate 1, both from numpy default_rng
with seed 3, in this order. (c) The ten sleep differences of student1908, with Q1 = 1.0 and Q3 = 1.8, so the line
is 1.4 + 0.593 z. The program checks the sleep line and the value 2.38 of the line at 1.645.
"""

from statistics import NormalDist, median

import numpy as np

from mhb.figlib import FULL, figure, style

ND = NormalDist()
Z75 = ND.inv_cdf(0.75)
RNG = np.random.default_rng(3)
NORMAL = sorted(RNG.standard_normal(50).tolist())
EXPO = sorted(RNG.exponential(size=50).tolist())
SLEEP = sorted([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])


def quartile_line(s):
    n = len(s)
    q1, q3 = median(s[: n // 2]), median(s[(n + 1) // 2:])
    slope = (q3 - q1) / (2 * Z75)
    return (q1 + q3) / 2, slope


def positions(n):
    return [ND.inv_cdf((k - 0.5) / n) for k in range(1, n + 1)]


B, M = quartile_line(SLEEP)
assert abs(B - 1.4) < 1e-12 and abs(M - 0.593) < 5e-4 and abs(B + M * 1.645 - 2.38) < 5e-3
assert abs(positions(10)[-1] - 1.645) < 5e-4

ALT = ("Three scatter plots with the normal quantile on the horizontal axis and the sorted data on the vertical "
       "axis, each with a straight line. (a) 50 points close to the line. (b) 50 points on a curve that bends "
       "upward, above the line at both ends. (c) Ten points, nine near the line and the highest, 4.6, far above "
       "it.")


@figure("p2-desc-qq", size=(FULL, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def qq(a, b, c):
    for p, s, ylim, yt, cap in ((a, NORMAL, (-3.5, 3.5), [-2, 0, 2], "normal"),
                                (b, EXPO, (-1, 5), [0, 2, 4], "waiting times"),
                                (c, SLEEP, (-1, 5), [0, 2, 4], "sleep")):
        z = positions(len(s))
        assert ylim[0] < min(s) and max(s) < ylim[1]
        p.axes(-2.6, 2.6, ylim[0], ylim[1], xlabel="z", ylabel="", xticks=[-2, 0, 2], yticks=yt,
               origin=(-2.6, ylim[0]), zero="", over=0.3)
        b0, m = quartile_line(s)
        lo, hi = -2.6, 2.6
        if b0 + m * hi > ylim[1]:
            hi = (ylim[1] - b0) / m
        if b0 + m * lo < ylim[0]:
            lo = (ylim[0] - b0) / m
        p.segment((lo, b0 + m * lo), (hi, b0 + m * hi), color="ink", width=style.VECTOR)
        for x, y in zip(z, s):
            p.point((x, y), color="accent", r=1.3 if len(s) > 10 else 1.7)
        p.caption = cap
