"""P5, Chapter 2, fig:mutu-maxent. The laws of largest entropy on the faces 1, ..., 6 with a given mean.

The law is proportional to r^x with r = 2^lambda. The program finds r by bisection for the means 2.5, 3.5 and 4.5, and
checks the quotients and the entropies of the caption.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

FACES = np.arange(1, 7)


def law(r):
    w = r ** FACES.astype(float)
    return w / w.sum()


def solve(mean):
    lo, hi = 0.1, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if law(mid) @ FACES < mean else (lo, mid)
    return lo


MEANS = [2.5, 3.5, 4.5]
RATIOS = [solve(m) for m in MEANS]
LAWS = [law(r) for r in RATIOS]
ENTROPIES = [float(-(p * np.log2(p)).sum()) for p in LAWS]
assert np.allclose(RATIOS, [0.690, 1, 1.449], atol=6e-4)
assert np.allclose(ENTROPIES, [2.328, 2.585, 2.328], atol=6e-4)
assert np.allclose(LAWS[2], [0.054, 0.079, 0.114, 0.165, 0.240, 0.348], atol=6e-4)
assert np.allclose(LAWS[0], LAWS[2][::-1])

ALT = ("Three panels with six bars each for the faces 1 to 6. Mean 2.5: the bars fall from 0.348 to 0.054. Mean 3.5: all "
       "bars have the height 0.167. Mean 4.5: the bars rise from 0.054 to 0.348.")


@figure("p5-mutu-maxent", size=(FULL, 1.85), panels=3, aspect="auto", alt=ALT)
def maxent(*panels):
    for c, m, p in zip(panels, MEANS, LAWS):
        for x, v in zip(FACES, p):
            c.polygon([(x - 0.36, 0), (x + 0.36, 0), (x + 0.36, v), (x - 0.36, v)], fill=tint("accent", 0.6),
                      color="accent", width=0.7)
        c.axes(0.3, 6.6, 0, 0.38, xlabel="", ylabel="", xticks=range(1, 7), yticks=[0.1, 0.2, 0.3], over=0.02,
               origin=(0.3, 0), zero="")
        c.caption = f"mean ${m}$"
