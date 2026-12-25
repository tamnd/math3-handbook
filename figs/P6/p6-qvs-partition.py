"""P6, Chapter 1, fig:qvs-partition. A Brownian path on [0, 1] and its increments along 8 equal pieces.

The path has 1024 steps and the generator has seed 14. The program checks that the bars add up to the sums Q and V of
the partition, and that the path stays in the window.
"""

import numpy as np
from _qvs import sums, thin, walk

from mhb.figlib import FULL, figure

N, PIECES = 1024, 8
H = 1 / N
B = walk(np.random.default_rng(14), N, H)
T = H * np.arange(N + 1)
STEP = N // PIECES
KNOTS = [(k / PIECES, float(B[k * STEP])) for k in range(PIECES + 1)]
BARS = [(KNOTS[k][0], KNOTS[k - 1][1], KNOTS[k][1]) for k in range(1, PIECES + 1)]
Q, V = sums(B, STEP)
assert abs(sum((y1 - y0) ** 2 for _, y0, y1 in BARS) - Q) < 1e-12
assert abs(sum(abs(y1 - y0) for _, y0, y1 in BARS) - V) < 1e-12
assert -1.4 < B.min() and B.max() < 1.4
Y0, Y1 = float(B.min()) - 0.1, float(B.max()) + 0.1

ALT = ("A ragged path that starts at height 0 at the time 0 and ends at the time 1. Eight short vertical bars stand at "
       "the times 1/8, 2/8, up to 1; each bar runs from the height of the path at the previous of these times to its "
       "height at its own time. A dashed polygon joins the nine dots of the path at the times 0, 1/8, up to 1.")


@figure("p6-qvs-partition", size=(FULL, 2.1), aspect="auto", alt=ALT)
def partition(c):
    c.axes(0, 1.04, Y0, Y1, xlabel="t", ylabel="B_t", xticks=[0.25, 0.5, 0.75, 1], yticks=[-0.5, 0.5, 1], over=0.05,
           zero="", halo=True)
    c.curve(thin(T, B, cols=400), color="series1", width=0.5)
    c.path(KNOTS, color="ink", width=0.8, dash="dashed")
    for x, y0, y1 in BARS:
        c.path([(x, y0), (x, y1)], color="series2", width=1.6)
    for p in KNOTS:
        c.point(p, color="ink", r=1.5)
