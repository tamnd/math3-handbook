"""P7, Chapter 7, fig:dnkc-two-samples. Two simulated samples of 50 values from N(0, 1) and N(0.4, 1), their empirical
distribution functions, and the place of the largest distance. The program checks that this distance is 14/50.
"""

import numpy as np

from mhb.figlib import WIDE, figure

N = 50
RNG = np.random.default_rng(338)
FIRST = np.sort(RNG.standard_normal(N))
SECOND = np.sort(RNG.normal(0.4, 1, N))
ALL = np.sort(np.concatenate([FIRST, SECOND]))


def count(sample, t):
    return int(np.searchsorted(sample, t, side="right"))


DIFF = [count(FIRST, t) - count(SECOND, t) for t in ALL]
TOP = int(np.argmax(DIFF))
assert max(DIFF) == 14 and min(DIFF) > -14
AT = float(ALL[TOP] + ALL[TOP + 1]) / 2
LOW, HIGH = count(SECOND, AT) / N, count(FIRST, AT) / N
assert abs(HIGH - LOW - 0.28) < 1e-12
assert -2.9 < ALL[0] and ALL[-1] < 2.9


def steps(sample):
    pts = [(-3.0, 0.0)]
    for i, v in enumerate(sample):
        pts += [(float(v), i / N), (float(v), (i + 1) / N)]
    return pts + [(3.0, 1.0)]


ALT = ("Two step functions that rise from 0 to 1 between -3 and 3. The solid one is mostly above the dashed one. A thick "
       "vertical line near 0.2 joins them, where their distance is 0.28.")


@figure("p7-dnkc-two-samples", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def two_samples(c):
    c.axes(-3, 3, 0, 1, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1], over=0.1, zero="", origin=(-3, 0))
    c.curve(steps(FIRST), color="ink", width=0.8)
    c.curve(steps(SECOND), color="ink", width=0.8, dash="dashed")
    c.segment((AT, LOW), (AT, HIGH), color="accent", width=2.2)
