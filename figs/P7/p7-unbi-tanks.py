"""P7, Chapter 3, fig:unbi-tanks. The law of the largest of n = 4 numbers from 1, ..., 74. The program checks that the
mean is 60 and that the best unbiased estimator has the mean 74.
"""

from math import comb

from mhb.figlib import FULL, figure

N, SIZE = 74, 4
LAW = [(m, comb(m - 1, SIZE - 1) / comb(N, SIZE)) for m in range(SIZE, N + 1)]
MEAN = sum(m * q for m, q in LAW)
assert abs(sum(q for _, q in LAW) - 1) < 1e-12 and abs(MEAN - 60) < 1e-9 and abs(1.25 * MEAN - 1 - N) < 1e-9

ALT = ("Thin bars over the whole numbers from 4 to 74. The heights grow faster and faster, from almost 0 below 20 to "
       "0.054 at 74, where the bars stop. A dashed vertical line is at 60.")


@figure("p7-unbi-tanks", size=(0.8 * FULL, 1.75), aspect="auto", alt=ALT)
def tanks(c):
    c.axes(0, 78, 0, 0.058, xlabel="m", ylabel="", xticks=[20, 40, 60, 74], yticks=[0.02, 0.04], over=0.003)
    for m, q in LAW:
        c.segment((m, 0), (m, q), color="accent", width=1.7)
    c.segment((60, 0), (60, 0.055), color="ink", width=1.0, dash="dashed")
    c.label((59, 0.05), "mean 60", pos="left", math=False, size="footnotesize")
