"""P8, Chapter 10, fig:chn-opening. The maximum of Brownian motion and the union bound.

Panel (a) is a path of Brownian motion with 2048 steps and a fixed seed. Panel (b) shows the mean of the maximum over
the grid 1/N, 2/N, ..., 1. By the formula of Spitzer it is the sum of 1/sqrt(2 pi k) over k < N, divided by sqrt(N).
The program checks this for N = 2 and N = 16 by samples, that the means grow to sqrt(2/pi), and that the bound
sqrt(2 log N) is above them.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(31)
STEPS = 2048
PATH = np.concatenate([[0.0], np.cumsum(rng.standard_normal(STEPS)) / math.sqrt(STEPS)])
TOP = int(np.argmax(PATH))
assert 0.2 < TOP / STEPS < 0.9 and 0.5 < PATH[TOP] < 1.5

SIZES = [2**k for k in range(1, 18)]
TERMS = np.concatenate([[0.0], np.cumsum(1 / np.sqrt(2 * math.pi * np.arange(1, SIZES[-1])))])
MEAN = [float(TERMS[n - 1]) / math.sqrt(n) for n in SIZES]
LIMIT = math.sqrt(2 / math.pi)
for n in (2, 16):
    sample = (np.cumsum(rng.standard_normal((200_000, n)), axis=1) / math.sqrt(n)).max(axis=1)
    assert abs(sample.mean() - TERMS[n - 1] / math.sqrt(n)) < 4 * sample.std() / math.sqrt(200_000)
assert MEAN == sorted(MEAN) and MEAN[-1] < LIMIT < MEAN[-1] + 0.005
assert all(m < math.sqrt(2 * math.log(n)) for m, n in zip(MEAN, SIZES))

ALT = ("(a) A rough path that starts at 0, with a dot at its highest point. (b) Dots rise from 0.28 for N = 2 and stay "
       "just below a dashed line at 0.8. A solid curve rises from 1.2 to 4.9.")


@figure("p8-chn-opening", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    lo, hi = float(PATH.min()), float(PATH.max())
    a.axes(0, 1, min(lo, 0) - 0.05, hi + 0.1, xlabel="t", ylabel="B_t", xticks=[1], yticks=[],
           origin=(0, min(lo, 0) - 0.05), over=0.07)
    a.curve([(k / STEPS, float(PATH[k])) for k in range(0, STEPS + 1, 2)], color="accent", width=0.6)
    a.point((TOP / STEPS, float(PATH[TOP])), color="ink", r=2.0)
    a.caption = "one path"
    lg = math.log10
    b.axes(0, 5.2, 0, 5, xlabel="N", ylabel="", xticks=[1, 3, 5], xticklabels=["10", "10^3", "10^5"],
           yticks=[1, 2, 3, 4], over=0.2)
    b.curve([(x, math.sqrt(2 * math.log(10**x))) for x in np.linspace(lg(2), lg(SIZES[-1]), 80).tolist()],
            color="ink", width=1.0)
    b.segment((0, LIMIT), (lg(SIZES[-1]), LIMIT), color="ink", width=0.8, dash="dashed")
    for n, m in zip(SIZES, MEAN):
        b.point((lg(n), m), color="accent", r=1.5)
    b.label((3, math.sqrt(6 * math.log(10))), "\\sqrt{2 \\log N}", pos="above left", size="footnotesize")
    b.label((3.4, LIMIT), "\\sqrt{2/\\pi}", pos="above", size="footnotesize")
    b.caption = "mean of the maximum"
