"""P3, Chapter 11, fig:mconv-opening. Pólya's urn from one red and one blue ball.

numpy seed 1 runs twenty urns for 2000 draws, and then 10000 more. Each draw is red with the probability M_n, the
fraction of red balls, and adds one ball of the drawn colour. Panel (a) draws M_n for the twenty urns. Panel (b)
draws a histogram of M_2000 in the 10000 urns, with bins of width 0.05, and the uniform density 1. The program checks
that each bin height is within 0.25 of 1 and that the mean of M_2000 is within 0.01 of 1/2.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(1)
N = 2000


def urns(k):
    red = np.ones(k)
    path = np.empty((k, N + 1))
    path[:, 0] = 0.5
    for n in range(N):
        red += rng.random(k) < red / (n + 2)
        path[:, n + 1] = red / (n + 3)
    return path


PATHS = urns(20)
LAST = urns(10000)[:, -1]
W = 0.05
COUNT, _ = np.histogram(LAST, bins=np.arange(0, 1 + W / 2, W))
HEIGHT = COUNT / (len(LAST) * W)
assert np.abs(HEIGHT - 1).max() < 0.25 and abs(LAST.mean() - 0.5) < 0.01
TIMES = list(range(0, 50)) + list(range(50, N + 1, 10))

ALT = ("Two panels. (a) Twenty curves for the fraction of red balls. Each one moves widely in the first draws and "
       "then flattens out at its own level between 0 and 1. (b) A histogram of the final fractions with roughly "
       "equal bars, under a flat line at height 1.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-mconv-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 2, 0, 1, xlabel="n", ylabel="M_n", xticks=[0.5, 1, 1.5, 2],
           xticklabels=["500", "1000", "1500", "2000"], yticks=[0.25, 0.5, 0.75, 1], over=0.1)
    for i in range(20):
        a.curve([(n / 1000, float(PATHS[i, n])) for n in TIMES], color=SER[i % 5], width=0.5)
    a.caption = r"twenty urns"
    b.axes(0, 1, 0, 1.5, xlabel="x", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.5, 1, 1.5], over=0.08)
    for j, h in enumerate(HEIGHT):
        b.region([(j * W, 0), ((j + 1) * W, 0), ((j + 1) * W, float(h)), (j * W, float(h))], color="series1",
                 edge="series1", width=0.3)
    b.segment((0, 1), (1, 1), color="series2", width=1.0)
    b.label((0.5, 1.18), r"\text{uniform density}", pos="above", size="footnotesize", color="series2")
    b.caption = r"$M_{2000}$ in $10\,000$ urns"
