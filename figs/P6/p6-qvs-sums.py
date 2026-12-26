"""P6, Chapter 1, fig:qvs-sums. The two sums of one Brownian path on [0, 1] along n = 1, 2, 4, ..., 4096 equal pieces.

The path has 4096 steps and the generator has seed 1. The program checks that the sum of squares for n = 4096 is
within four standard deviations sqrt(2/n) of 1, and that the sum of absolute increments is within 10 percent of its
mean sqrt(2n/pi) for n = 1024 and 4096.
"""

import math

import numpy as np
from _qvs import sums, walk

from mhb.figlib import FULL, figure

N = 4096
B = walk(np.random.default_rng(1), N, 1 / N)
JS = list(range(13))
QS, VS = zip(*(sums(B, N // 2 ** j) for j in JS))
assert abs(QS[-1] - 1) < 4 * math.sqrt(2 / N)
for j in (10, 12):
    assert abs(VS[j] / math.sqrt(2 * 2 ** j / math.pi) - 1) < 0.1
assert max(QS) < 2.4 and min(VS) > 2 ** -3
LV = [math.log2(v) for v in VS]

ALT = ("Two panels with log2 of n from 0 to 12 on the horizontal axes, marked 1, 16, 256 and 4096. Left: dots for the "
       "sum of squares, which wander for small n and settle on a dashed horizontal line at 1. Right: dots for the sum "
       "of absolute increments on a logarithmic scale, which climb along a dashed straight line, the curve "
       "sqrt(2n/pi).")

XT, XL = [0, 4, 8, 12], ["1", "16", "256", "4096"]


@figure("p6-qvs-sums", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def two_sums(a, b):
    a.axes(0, 12.6, 0, 2.5, xlabel="n", ylabel="Q", xticks=XT, xticklabels=XL, yticks=[1, 2], over=0.3, zero="")
    a.path([(0, 1), (12.6, 1)], color="ink", width=0.8, dash="dashed")
    a.path(list(zip(JS, QS)), color="series1", width=0.6)
    for j, q in zip(JS, QS):
        a.point((j, q), color="series1", r=1.4)
    b.axes(0, 12.6, -3, 6.5, xlabel="n", ylabel="V", xticks=XT, xticklabels=XL, yticks=[-2, 0, 2, 4, 6],
           yticklabels=["1/4", "1", "4", "16", "64"], origin=(0, -3), over=0.3, zero="")
    b.path([(j, 0.5 * (j + 1 - math.log2(math.pi))) for j in (0, 12.6)], color="ink", width=0.8, dash="dashed")
    b.path(list(zip(JS, LV)), color="series1", width=0.6)
    for j, v in zip(JS, LV):
        b.point((j, v), color="series1", r=1.4)
