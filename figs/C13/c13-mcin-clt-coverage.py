"""C13, Chapter 1, fig:mcin-clt-coverage. The coverage of the interval mean +- 1.96 s_n/sqrt(n) for the integrals of
e^U (value e - 1) and of U^(-0.45) (value 1/0.55), estimated from 4000 runs for each n, with numpy's generator and
the seed 1300 + n for e^U and 2300 + n for U^(-0.45). Checked: for e^U the coverage lies in [0.925, 0.965] for every
n >= 30; for U^(-0.45) it is below 0.80 at n = 10 and below 0.95 at n = 10^4."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

NS = [10, 20, 30, 50, 100, 200, 300, 500, 1000, 2000, 5000, 10000]
RUNS = 4000
Z = 1.959963984540054


def coverage(g, theta, n, seed):
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(RUNS // 500):
        y = g(rng.random((500, n)))
        m = y.mean(axis=1)
        s = y.std(axis=1, ddof=1)
        hits += int((np.abs(m - theta) <= Z * s / math.sqrt(n)).sum())
    return hits / RUNS


LIGHT = [coverage(np.exp, math.e - 1, n, 1300 + n) for n in NS]
HEAVY = [coverage(lambda u: (1 - u) ** -0.45, 1 / 0.55, n, 2300 + n) for n in NS]
assert all(0.925 <= c <= 0.965 for n, c in zip(NS, LIGHT) if n >= 30)
assert HEAVY[0] < 0.80 and HEAVY[-1] < 0.95

ALT = ("A plot of coverage from 0.7 to 1 against n from 10 to 10000 on a log scale, with a dashed line at 0.95. "
       f"The light-tailed integrand starts at {LIGHT[0]:.2f} and stays near the dashed line from n = 30 on. The "
       f"heavy-tailed integrand starts at {HEAVY[0]:.2f} and climbs slowly to {HEAVY[-1]:.2f} at n = 10000.")


@figure("c13-mcin-clt-coverage", size=(FULL, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1, 4.1, 0.7, 1.0, xlabel="n", ylabel=r"\text{coverage}", xticks=range(1, 5),
           xticklabels=[f"10^{{{j}}}" for j in range(1, 5)], yticks=[0.7, 0.8, 0.9, 0.95, 1.0],
           origin=(1, 0.7), over=0.1)
    c.segment((1, 0.95), (4.1, 0.95), color="muted", width=style.CTRL, dash="dashed")
    for vals, col, name, pos in ((LIGHT, "series1", "e^U", "above"), (HEAVY, "series2", "U^{-0.45}", "below")):
        pts = [(math.log10(n), v) for n, v in zip(NS, vals)]
        c.polyline(pts, color=col, width=style.VECTOR)
        for p in pts:
            c.point(p, color=col, r=1.5)
        c.label(pts[3], name, pos=pos, color=col, size="footnotesize")
