"""P2, Chapter 2, fig:sdist-mean-histograms (01-sdist-statistics.md). The law of the mean of exponential samples.

The method: with the seed 1, 20000 samples of size n = 1, 4, 16 from the exponential law with the mean 1, drawn in
this order. Each panel is the density histogram of the 20000 means, with the bin width 0.1 (n = 1, 4) or 0.05
(n = 16), and the normal density with the mean 1 and the variance 1/n. The program checks the standard deviations
1.00, 0.50, 0.25 and the skews 2.0, 1.0, 0.5 of the caption, to the printed digits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

RNG = np.random.default_rng(1)
NS = [1, 4, 16]
MEANS = [RNG.exponential(1, (20000, n)).mean(1) for n in NS]
for n, m, sd, sk in zip(NS, MEANS, [1.0, 0.5, 0.25], [2.0, 1.0, 0.5]):
    assert round(m.std(), 2) == sd
    assert round(float(((m - m.mean()) ** 3).mean() / m.std() ** 3), 1) == sk

ALT = ("Three histograms of sample means. For n = 1 the histogram falls from a peak at 0 like the exponential "
       "density, far from the bell curve drawn over it. For n = 4 it is a skewed hump. For n = 16 it is narrow and "
       "close to the bell curve centred at 1.")


def panel(c, n, m, x1, y1, w, yticks):
    c.axes(0, x1, 0, y1, xlabel=r"\overline{x}", ylabel="", xticks=[1, 2, 3] if x1 > 2 else [0.5, 1, 1.5, 2],
           yticks=yticks, origin=(0, 0), zero="")
    edges = np.arange(0, x1 + w / 2, w)
    h, _ = np.histogram(m, bins=edges)
    h = h / (len(m) * w)
    pts = [(0, 0)]
    for e0, e1, v in zip(edges[:-1], edges[1:], h):
        pts += [(e0, min(v, y1)), (e1, min(v, y1))]
    pts.append((edges[-1], 0))
    c.polygon(pts, fill=tint("series1", 0.75), color="series1", width=0.4)
    s = 1 / math.sqrt(n)
    c.function(lambda x: math.exp(-((x - 1) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi)), 0, x1, n=200,
               color="series2")
    c.caption = rf"$n = {n}$"


@figure("p2-sdist-mean-histograms", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def histograms(a, b, c):
    panel(a, 1, MEANS[0], 4, 1.0, 0.1, [0.5, 1.0])
    panel(b, 4, MEANS[1], 3, 1.0, 0.1, [0.5, 1.0])
    panel(c, 16, MEANS[2], 2, 1.8, 0.05, [0.5, 1.0, 1.5])
