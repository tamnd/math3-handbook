"""P2, Chapter 9, fig:boot-coverage (04-boot-intervals.md). The coverage of three bootstrap intervals for an exponential mean.

For each n in 5, 10, 20, 40, 80 the program draws R = 1000 samples from the exponential law with mean 1 (numpy
generator, seed 7) and, for each sample, B = 1000 bootstrap samples. It forms the 95 percent percentile, basic and
bootstrap-t intervals for the mean and counts how often they contain the true mean 1. The Monte Carlo standard error
of a coverage near 0.95 is about 0.007. The program checks that the bootstrap-t interval is the closest to 0.95 at
n = 5 and that all three coverages rise toward 0.95 as n grows.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

NS, R, B = (5, 10, 20, 40, 80), 1000, 1000
rng = np.random.default_rng(7)
COV = {"percentile": [], "basic": [], "bootstrap-t": []}
for n in NS:
    hit = {k: 0 for k in COV}
    for _ in range(R):
        x = rng.exponential(1.0, n)
        xb = x[rng.integers(0, n, (B, n))]
        m, sb = xb.mean(axis=1), xb.std(axis=1, ddof=1)
        xbar, s = x.mean(), x.std(ddof=1)
        lo, hi = np.quantile(m, [0.025, 0.975], method="inverted_cdf")
        ok = sb > 0
        t = (m[ok] - xbar) / (sb[ok] / math.sqrt(n))
        tl, th = np.quantile(t, [0.025, 0.975], method="inverted_cdf")
        hit["percentile"] += lo <= 1 <= hi
        hit["basic"] += 2 * xbar - hi <= 1 <= 2 * xbar - lo
        hit["bootstrap-t"] += xbar - th * s / math.sqrt(n) <= 1 <= xbar - tl * s / math.sqrt(n)
    for k in COV:
        COV[k].append(hit[k] / R)
assert abs(COV["bootstrap-t"][0] - 0.95) < min(abs(COV["percentile"][0] - 0.95), abs(COV["basic"][0] - 0.95))
for k in COV:
    assert COV[k][-1] > COV[k][0]

ALT = ("Three broken lines of coverage against the sample size n, on a logarithmic scale from 5 to 80, with a dashed "
       "line at the nominal level 0.95. The bootstrap-t line stays near 0.93 to 0.95. The percentile and basic lines "
       "start lower, near 0.78 and 0.76 at n equal to 5, and rise toward 0.95, with the basic line the lowest.")


LABEL_Y = {"bootstrap-t": 0.958, "percentile": 0.924, "basic": 0.89}


@figure("p2-boot-coverage", size=(FULL, 2.0), aspect="auto", alt=ALT)
def coverage(a):
    xs = [math.log2(n / 5) for n in NS]
    a.axes(0, 4.9, 0.74, 0.98, xlabel="n", ylabel=r"\text{coverage}", xticks=xs, xticklabels=[str(n) for n in NS],
           yticks=[0.8, 0.85, 0.9, 0.95], origin=(0, 0.74), zero="", over=0.03)
    a.segment((0, 0.95), (4.3, 0.95), color="ink", width=style.CTRL, dash="dashed")
    for (k, v), col in zip(COV.items(), ("series1", "series2", "series3")):
        pts = list(zip(xs, v))
        a.polyline(pts, color=col, width=style.VECTOR)
        for p in pts:
            a.point(p, color=col, r=1.4)
        a.text((4.05, LABEL_Y[k]), k, pos="right", size="scriptsize", color=col)
