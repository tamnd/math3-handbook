"""P6, Chapter 1, fig:qvs-poisson. A path of the compensated Poisson process M_t = N_t - 2t of rate 2 on [0, 1], with
[M]_t = N_t and <M>_t = 2t.

The jump times are partial sums of exponential gaps of mean 1/2 from the generator with seed 6. The program checks
that there are between 2 and 5 jumps in [0, 1], at least 0.08 apart, so that each one can be seen, and that the path
stays above -1.2. The time axis is drawn at the height -1.3, below the curves, so that the first step N_t = 0 of the
staircase can be seen.
"""

import numpy as np

from mhb.figlib import FULL, figure

RATE = 2.0
rng = np.random.default_rng(6)
JUMPS = []
t = rng.exponential(1 / RATE)
while t < 1:
    JUMPS.append(float(t))
    t += rng.exponential(1 / RATE)
assert 2 <= len(JUMPS) <= 5
assert min(np.diff([0.0] + JUMPS + [1.0])) > 0.08
assert min(k - RATE * s for k, s in enumerate(JUMPS)) > -1.2 and len(JUMPS) - RATE > -1.2
EDGES = [0.0] + JUMPS + [1.0]
PIECES = [(EDGES[k], EDGES[k + 1], k) for k in range(len(EDGES) - 1)]
TOP = len(JUMPS) + 0.4

ALT = ("Three graphs over the time from 0 to 1. A solid saw-tooth path starts at 0, falls with slope 2, and jumps up by "
       "1 at each of " + str(len(JUMPS)) + " random times. A dashed staircase starts at 0 and steps up by 1 at the "
       "same times. A dotted straight line rises from 0 to 2.")


@figure("p6-qvs-poisson", size=(FULL, 2.2), aspect="auto", alt=ALT)
def poisson(c):
    c.axes(0, 1.06, -1.3, TOP, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1, 2, 3], over=0.05, zero="",
           halo=True, origin=(0.0, -1.3))
    c.path([(0, 0), (1, 2)], color="series3", width=0.8, dash="dotted")
    for a, b, k in PIECES:
        c.path([(a, k), (b, k)], color="series2", width=0.8, dash="dashed")
        c.path([(a, k - RATE * a), (b, k - RATE * b)], color="series1", width=1.2)
    for k, s in enumerate(JUMPS):
        c.point((s, k - RATE * s), color="series1", hollow=True, r=1.6)
        c.point((s, k + 1 - RATE * s), color="series1", r=1.6)
    c.label((1.0, len(JUMPS) - RATE), "M_t", pos="right")
    c.label((1.0, len(JUMPS)), "N_t", pos="right")
    c.label((1.0, 2.0), "2t", pos="right")
