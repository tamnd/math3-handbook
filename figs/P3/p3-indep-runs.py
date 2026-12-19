"""P3, Chapter 3, fig:indep-runs. How many of the events "a run of r_n heads starts at n" happen up to N.

On one sequence of fair tosses (Python's random with seed 5), A_n is the event that the tosses n, ..., n + r_n - 1
are all heads, with r_n = ceil(c log2 n). For c = 0.8 and c = 1.2, the solid curve is the number of n in [2, N]
for which A_n happens, against log2 N for N up to 2^20, and the dashed curve is its mean, the sum of 2^{-r_n}. For
c = 0.8 the sum diverges like N^{0.2} and the count keeps growing with it; for c = 1.2 the sum converges and the count
stops. The program checks that the count for c = 0.8 at N = 2^20 is within five standard deviations of its mean
(the deviation from the exact variance of the count) and that the count for c = 1.2 stays below 20.
"""

import math
import random

from mhb.figlib import FULL, figure

K = 20
NMAX = 1 << K
rng = random.Random(5)


def rlen(n, c):
    return max(1, math.ceil(c * math.log2(n) - 1e-12))


xs = [rng.random() < 0.5 for _ in range(NMAX + 40)]
h = [0] * (len(xs) + 1)          # h[i]: the run of heads from toss i + 1
for i in range(len(xs) - 1, -1, -1):
    h[i] = h[i + 1] + 1 if xs[i] else 0
CURVES = {}
for c in (0.8, 1.2):
    cnt, mean, pts, mpts = 0, 0.0, [], []
    for n in range(2, NMAX + 1):
        r = rlen(n, c)
        cnt += h[n - 1] >= r
        mean += 2.0 ** -r
        if n & (n - 1) == 0 or n % 4096 == 0:
            pts.append((math.log2(n), cnt))
            mpts.append((math.log2(n), mean))
    CURVES[c] = (pts, mpts, cnt, mean)


def variance(nmax, c):
    v = 0.0
    for m in range(2, nmax + 1):
        rm = rlen(m, c)
        pm = 2.0 ** -rm
        v += pm - pm * pm
        for n in range(m + 1, min(m + rm, nmax + 1)):
            rn = rlen(n, c)
            v += 2 * (2.0 ** -(max(m + rm, n + rn) - m) - pm * 2.0 ** -rn)
    return v


_, _, c08, m08 = CURVES[0.8]
assert abs(c08 - m08) < 5 * math.sqrt(variance(NMAX, 0.8))
assert CURVES[1.2][2] < 20

ALT = ("Against log2 N from 1 to 20, two rising step curves with dashed mean curves beside them. The upper pair, "
       "for c = 0.8, keeps rising to about " + f"{c08}" + " events. The lower pair, for c = 1.2, rises to a few "
       "events and then stays flat.")


@figure("p3-indep-runs", size=(FULL, 2.2), aspect="auto", alt=ALT)
def runs(c):
    top = 10 * math.ceil(max(c08, m08) / 10) + 5
    c.axes(0, K + 0.8, 0, top, xlabel=r"\log_2 N", ylabel="", xticks=[4, 8, 12, 16, 20],
           yticks=list(range(10, top, 10)), origin=(0, 0), over=0.03)
    for (cc, col) in ((0.8, "series1"), (1.2, "series2")):
        pts, mpts, cnt, mean = CURVES[cc]
        stair = []
        for (x, y), (x2, _) in zip(pts, pts[1:] + [(K, None)]):
            stair += [(x, y), (x2, y)]
        c.path(stair, color=col, width=0.9)
        c.curve(mpts, color=col, width=0.6, dash="dashed")
        if cc < 1:
            c.label((K, cnt), f"c = {cc}", pos="right", size="footnotesize", color=col)
        else:  # above both curves of c = 1.2, and off the axis label
            c.label((K - 0.3, cnt + 8), f"c = {cc}", pos="left", size="footnotesize", color=col)
    c.caption = r"solid: the count of the $A_n$ with $n \le N$; dashed: $\sum_{n \le N} 2^{-r_n}$"
