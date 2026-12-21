"""C5, Chapter 6, fig:msel-pitfall. Simulated noise: 50 data sets (seeds 1 to 50), each with 50 rows, labels from
fair coins and 1000 standard normal features independent of the labels, so every classifier has the true error 1/2.
The nearest centroid rule uses the m features with the largest difference of the class means. The curves are the
10-fold cross-validated error rates, averaged over the data sets, when the m features are chosen once on all 50
rows (outside the folds) and when they are chosen again in each fold from its training rows (inside). The program
checks the numbers that the text quotes: outside, 0.307 for m = 1 and 0.010 for m = 100; inside, between 0.47 and
0.52 for every m."""

import math

import numpy as np

from _msel import NOISE_MS, noise_table
from mhb.figlib import WIDE, figure

T = np.array(noise_table())
OUT, INN = T[:, 1], T[:, 2]
assert [round(OUT[0], 3), round(OUT[-1], 3)] == [0.307, 0.010] and np.all(np.diff(OUT) < 0)
assert INN.min() > 0.47 and INN.max() < 0.52

ALT = ("Error rate against the number of selected features m on a logarithmic scale, m = 1, 2, 5, 10, 20, 50 and 100. "
       "A dotted line at 0.5 is the true error. With the features chosen inside the folds the estimate stays near 0.5 "
       "for every m. With the features chosen once on all rows the estimate falls from 0.307 at m = 1 to 0.010 at "
       "m = 100.")


@figure("c5-msel-pitfall", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def pitfall(c):
    lx = [math.log10(m) for m in NOISE_MS]
    c.axes(0, 2.1, 0, 0.6, xlabel="m", ylabel=r"\text{CV error}", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6], origin=(0, 0), zero="0", over=0.03)
    c.path([(0, 0.5), (2.05, 0.5)], color="muted", width=0.6, dash="dotted")
    c.path(list(zip(lx, INN)), color="series1", width=1.0)
    c.path(list(zip(lx, OUT)), color="series2", width=1.0)
    for x, a, b in zip(lx, INN, OUT):
        c.point((x, a), color="series1", r=1.4)
        c.point((x, b), color="series2", r=1.4)
    c.text((1.0, 0.53), "selection inside the folds", pos="above", color="series1", size="footnotesize")
    c.text((0.85, 0.16), "selection outside the folds", pos="right", color="series2", size="footnotesize")
