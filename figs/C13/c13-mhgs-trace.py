"""C13, Chapter 7, fig:mhgs-trace. Trace plots of two independence samplers for the gamma target pi(x) = x e^{-x} on
(0, inf), with the exponential proposals of rates beta = 1/2 and beta = 2, from x = 1, with numpy's generator and
the seed 73. Each panel shows the first 5000 steps and the mean 2 of pi as a dashed line. Checked: over 10^5 steps
the acceptance rates lie within 0.02 of the rates 0.758 and 0.216 of the Go program, which uses another generator;
in the 5000 steps shown, the longest stay of the chain with beta = 2 is at least 20 times the longest stay of the
chain with beta = 1/2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402


def run(beta, n, seed=73):
    rng = np.random.default_rng(seed)
    ys = rng.exponential(1 / beta, n)
    us = rng.random(n)
    x = 1.0
    out = np.empty(n)
    acc = 0
    for k in range(n):
        y = ys[k]
        la = math.log(y) - (1 - beta) * y - math.log(x) + (1 - beta) * x
        if la >= 0 or us[k] < math.exp(la):
            x = y
            acc += 1
        out[k] = x
    return out, acc / n


def longest_stay(p):
    best, run_len = 1, 1
    for k in range(1, len(p)):
        run_len = run_len + 1 if p[k] == p[k - 1] else 1
        best = max(best, run_len)
    return best


T = 5000
PATHS = []
for beta, want in ((0.5, 0.758), (2.0, 0.216)):
    p, rate = run(beta, 100000)
    assert abs(rate - want) < 0.02, (beta, rate)
    PATHS.append(p[:T])
S0, S1 = longest_stay(PATHS[0]), longest_stay(PATHS[1])
assert S1 >= 20 * S0, (S0, S1)
YMAX = math.ceil(max(p.max() for p in PATHS) + 0.5)

ALT = ("Two panels of trace plots over 5000 steps, with a dashed line at the mean 2. Left, rate one half: a dense "
       f"band of spikes between 0 and about {PATHS[0].max():.0f}, with no visible flat parts. Right, rate 2: spikes "
       f"interrupted by flat stretches; the longest flat stretch lasts {S1} steps.")


@figure("c13-mhgs-trace", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    for cv, p in ((a, PATHS[0]), (b, PATHS[1])):
        cv.axes(0, 5, 0, YMAX, xlabel="n", ylabel="X_n", xticks=[0, 1, 2, 3, 4, 5],
                xticklabels=["0", "1000", "2000", "3000", "4000", "5000"], yticks=list(range(0, YMAX + 1, 2)),
                origin=(0, 0), over=0.2)
        cv.curve(np.c_[np.arange(T) / 1000, p], color="series1", width=0.4)
        cv.segment((0, 2), (5, 2), color="series3", width=style.CTRL, dash="dashed")
