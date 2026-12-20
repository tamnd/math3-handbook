"""P3, Chapter 13, fig:brown-opening. Simple random walks seen from far away.

numpy seed 1. Three walks with n = 10, 100 and 10 000 steps of +1 and -1, drawn as S_k / sqrt(n) against k / n, so
that time and space are rescaled as in the chapter. The walk with 10 000 steps is drawn at every 10th point. The
program also runs 20 000 walks of 100 steps and checks that the sample variance of S_n / sqrt(n) is within 0.03 of 1
and the sample covariance of the values at 3/10 and 7/10 is within 0.02 of 0.3.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(1)


def walk(n):
    s = np.concatenate([[0], np.cumsum(rng.choice([-1, 1], size=n))])
    return np.arange(n + 1) / n, s / np.sqrt(n)


PATHS = [walk(n) for n in (10, 100, 10000)]
MANY = np.cumsum(rng.choice([-1, 1], size=(20000, 100)), axis=1) / 10.0
assert abs(MANY[:, -1].var() - 1) < 0.03
assert abs(np.mean(MANY[:, 29] * MANY[:, 69]) - 0.3) < 0.02
LO = min(-1.1, min(float(p[1].min()) for p in PATHS) - 0.2)
HI = max(1.1, max(float(p[1].max()) for p in PATHS) + 0.2)

ALT = ("Three panels with the same axes, time from 0 to 1. (a) A walk of 10 steps, a zigzag of ten straight pieces. "
       "(b) A walk of 100 steps, a finer zigzag. (c) A walk of 10 000 steps, a rough curve with no visible steps.")


@figure("p3-brown-opening", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def opening(a, b, c):
    for pan, (t, w), n, step in zip((a, b, c), PATHS, ("10", "100", "10\\,000"), (1, 1, 10)):
        pan.axes(0, 1, LO, HI, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], origin=(0, LO), over=0.15)
        pan.path([(0, 0), (1, 0)], color="light", width=0.4)
        pan.curve(list(zip(t[::step], w[::step])), width=0.6)
        pan.caption = rf"$n = {n}$"
