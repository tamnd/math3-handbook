"""P3, Chapter 10, fig:mart-opening. The fortune of a player who bets one unit on each toss of a fair coin.

numpy seed 1 draws twenty fortunes S_n = X_1 + ... + X_n with fair signs X_k, for n = 0, ..., 100, and then
10000 more. Panel (a) draws the twenty paths. Panel (b) draws the mean of the 10000 fortunes at each n, with the
curves +-sqrt(n) of one standard deviation. The program checks that the mean stays within 0.1 of 0 and that the
sample standard deviation of S_100 is within 0.3 of 10.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(1)
N = 100
PATHS = np.concatenate([np.zeros((20, 1)), np.cumsum(rng.choice([-1, 1], size=(20, N)), axis=1)], axis=1)
MANY = np.cumsum(rng.choice([-1, 1], size=(10000, N)), axis=1)
MEAN = np.concatenate([[0.0], MANY.mean(axis=0)])
assert np.abs(MEAN).max() < 0.1 and abs(MANY[:, -1].std() - 10) < 0.3
TOP = int(np.abs(PATHS).max()) + 2

ALT = ("Two panels. (a) Twenty jagged paths that start at 0 and spread out over 100 steps, some up and some down. "
       "(b) A flat curve at 0 for the mean of many paths, between two curves that grow like the square root of n.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-mart-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 10, -TOP, TOP, xlabel="n", ylabel="S_n", xticks=[2.5, 5, 7.5, 10],
           xticklabels=["25", "50", "75", "100"], yticks=[-20, -10, 0, 10, 20], over=0.4,
           origin=(0, -TOP), zero="")
    for i in range(20):
        a.curve([(n / 10, float(PATHS[i, n])) for n in range(N + 1)], color=SER[i % 5], width=0.5)
    a.caption = r"twenty fortunes"
    b.axes(0, 10, -TOP, TOP, xlabel="n", ylabel="", xticks=[2.5, 5, 7.5, 10],
           xticklabels=["25", "50", "75", "100"], yticks=[-20, -10, 0, 10, 20], over=0.4,
           origin=(0, -TOP), zero="")
    b.curve([(n / 10, float(MEAN[n])) for n in range(N + 1)], color="series1", width=1.0)
    for s in (1, -1):
        b.curve([(n / 10, s * n ** 0.5) for n in range(N + 1)], color="series2", width=0.8, dash="dashed")
    b.label((8, 9 ** 0.5 * 10 ** 0.5 + 0.5), r"\sqrt{n}", pos="above", size="footnotesize", color="series2")
    b.label((6, 0.3), r"\text{mean}", pos="above", size="footnotesize", color="series1")
    b.caption = r"the mean of $10\,000$ fortunes"
