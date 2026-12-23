"""P8, Chapter 4, fig:tcd-norms. The operator norms of random square matrices of signs.

For n = 25, 50, 100 and 200 the program draws 1000 matrices of independent random signs with a fixed seed and computes
the root of the largest eigenvalue of R R^T. Each panel is a histogram with bins of width 0.1 on an interval of length 4
around the median. The program checks the medians, the standard deviations and the range that the text gives, and the
bounds sqrt(n) <= |R| <= n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIMS = (25, 50, 100, 200)
RUNS = 1000
MEDIAN = {25: 9.19, 50: 13.43, 100: 19.39, 200: 27.79}
SPREAD = {25: 0.34, 50: 0.35, 100: 0.34, 200: 0.31}


def norms(n):
    rng = np.random.default_rng(1)
    out = np.empty(RUNS)
    for k in range(RUNS):
        r = rng.integers(0, 2, (n, n)) * 2.0 - 1
        out[k] = math.sqrt(np.linalg.eigvalsh(r @ r.T)[-1])
    return out


NORM = {n: norms(n) for n in DIMS}
for n in DIMS:
    v = NORM[n]
    assert math.isclose(np.median(v), MEDIAN[n], abs_tol=6e-3) and math.isclose(v.std(), SPREAD[n], abs_tol=6e-3)
    assert math.sqrt(n) <= v.min() and v.max() <= n
    assert np.all(np.abs(v - MEDIAN[n]) < 2)
assert NORM[200].min() > 26.9 and NORM[200].max() < 28.8
assert math.isclose(4 * math.exp(-8.4**2 / 16), 0.05, abs_tol=2e-3)

ALT = ("Four histograms of operator norms, for n = 25, 50, 100 and 200. Each is a narrow bell of about the same width, "
       "with nearly all values within 1 of the median. The medians 9.19, 13.43, 19.39 and 27.79 are marked.")


@figure("p8-tcd-norms", size=(FULL, 1.5), panels=4, share=False, aspect="auto", alt=ALT)
def norm_panels(*panels):
    for c, n in zip(panels, DIMS):
        mid = MEDIAN[n]
        lo = round(mid, 1) - 2
        marks = [round(mid) - 1, round(mid) + 1]
        c.axes(lo, lo + 4, 0, 175, xlabel="", ylabel="", xticks=marks, yticks=[], origin=(lo, 0), over=0.02)
        count, edge = np.histogram(NORM[n], bins=np.linspace(lo, lo + 4, 41))
        assert count.sum() == RUNS and count.max() < 170
        for k, h in enumerate(count):
            if h:
                c.region([(edge[k], 0), (edge[k + 1], 0), (edge[k + 1], h), (edge[k], h)], color="accent")
        c.segment((mid, 0), (mid, 170), color="ink", width=0.8)
        c.caption = f"$n = {n}$"
