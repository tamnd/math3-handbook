"""P6, Chapter 1, fig:qvs-bracket-convergence. The sums Q_s(B, pi_n) of one Brownian path as functions of s in [0, 1],
for the partitions into n = 4, 16, 64 and 1024 equal pieces.

The path has 4096 steps and the generator has seed 2. Within a piece (t_{k-1}, t_k] the sum is the sum over the
earlier pieces plus (B_s - B_{t_{k-1}})^2. The program checks that each sum agrees with Q(B, pi_n) at s = 1, and that
the largest distance from the diagonal is the largest for n = 4 and the least, below 0.12, for n = 1024.
"""

import numpy as np
from _qvs import sums, walk

from mhb.figlib import FULL, figure

N = 4096
B = walk(np.random.default_rng(2), N, 1 / N)
S = np.arange(N + 1) / N
NS = [4, 16, 64, 1024]


def stopped_sums(n):
    m = N // n
    out = np.empty(N + 1)
    done = 0.0
    for k in range(n):
        piece = B[k * m:(k + 1) * m + 1] - B[k * m]
        out[k * m:(k + 1) * m + 1] = done + piece ** 2
        done += piece[-1] ** 2
    return out


CURVES = {n: stopped_sums(n) for n in NS}
for n in NS:
    assert abs(CURVES[n][-1] - sums(B, N // n)[0]) < 1e-12
DIST = [float(np.max(np.abs(CURVES[n] - S))) for n in NS]
assert DIST[0] > max(DIST[1:]) and DIST[3] < min(DIST[:3]) and DIST[3] < 0.12
TOP = max(float(c.max()) for c in CURVES.values()) + 0.05
assert max(float(c[:N // 4].max()) for c in CURVES.values()) < TOP - 0.9   # the key at the top left is clear

ALT = ("Four ragged curves over s from 0 to 1 that start at 0, and a dashed diagonal from (0, 0) to (1, 1). The "
       "curve for n = 4 strays furthest from the diagonal, the curves for n = 16 and 64 come closer, and the curve "
       "for n = 1024 almost follows it. A key at the top left names the four values of n.")


@figure("p6-qvs-bracket-convergence", size=(FULL, 2.3), aspect="auto", alt=ALT)
def bracket(c):
    c.axes(0, 1.05, 0, TOP, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 2], over=0.05)
    c.path([(0, 0), (1, 1)], color="ink", width=0.8, dash="dashed")
    for i, n in enumerate(NS):
        y = CURVES[n]
        c.curve([(float(s), round(float(v), 4)) for s, v in zip(S[::4], y[::4])] + [(1.0, float(y[-1]))],
                color=f"series{i + 1}", width=0.8)
        top = TOP - 0.1 - 0.22 * i
        c.path([(0.03, top), (0.09, top)], color=f"series{i + 1}", width=0.8)
        c.label((0.09, top), f"n = {n}", pos="right", size="small")
