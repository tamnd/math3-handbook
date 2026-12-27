"""P4, Chapter 1, fig:kext-cylinder. The cylinder A = {w(1) in [0, 1], w(3) in [1, 2]} for Gaussian paths.

numpy seed 2. The paths have the covariance min(s, t) on the grid of step 0.05 in [0, 4], built from independent
normal increments. Panel (a) draws the first 30 of 400 paths, those in A in the accent colour, and the two windows
[0, 1] at t = 1 and [1, 2] at t = 3 as bars. Panel (b) draws the pairs (w(1), w(3)) of all 400 paths, with the base
[0, 1] x [1, 2] of A. The program checks that some of the 30 paths are in A, and that the fraction of the 400 pairs in
the base is within 0.03 of the exact probability 0.0721, which it computes by the midpoint rule with erf.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

rng = np.random.default_rng(2)
DT, TMAX, M, SHOW = 0.05, 4.0, 400, 30
K = int(round(TMAX / DT))
T = np.arange(K + 1) * DT
PATHS = np.concatenate([np.zeros((M, 1)), np.cumsum(rng.standard_normal((M, K)) * math.sqrt(DT), axis=1)], axis=1)
i1, i3 = int(round(1 / DT)), int(round(3 / DT))
Y1, Y3 = PATHS[:, i1], PATHS[:, i3]
IN = (Y1 >= 0) & (Y1 <= 1) & (Y3 >= 1) & (Y3 <= 2)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


n = 20000
EXACT = sum(math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
            * (Phi((2 - x) / math.sqrt(2)) - Phi((1 - x) / math.sqrt(2))) for x in (np.arange(n) + 0.5) / n) / n
assert abs(EXACT - 0.0721) < 5e-5
assert IN[:SHOW].sum() >= 1
assert abs(IN.mean() - EXACT) < 0.03
assert PATHS.shape == (400, 81)

ALT = ("Two panels. (a) Thirty random paths on the times 0 to 4, most in grey; the few that pass through a bar at "
       "time 1 and a bar at time 3 are in colour. (b) A cloud of 400 points with a shaded rectangle from 0 to 1 "
       "across and 1 to 2 up; the points in the rectangle are in colour.")


@figure("p4-kext-cylinder", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def cylinder(a, b):
    a.axes(0, 4.1, -4, 4, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[-2, 2], over=0.15, zero="")
    for k in range(SHOW):
        if not IN[k]:
            a.curve(list(zip(T.tolist(), PATHS[k].tolist())), color="light", width=0.5)
    for k in range(SHOW):
        if IN[k]:
            a.curve(list(zip(T.tolist(), PATHS[k].tolist())), color="accent", width=0.9)
    for t, lo, hi in ((1, 0, 1), (3, 1, 2)):
        a.segment((t, lo), (t, hi), color="ink", width=2.0)
    a.caption = r"$30$ paths and the windows of $A$"
    b.axes(-3.5, 3.5, -5, 5, xlabel=r"\omega(1)", ylabel=r"\omega(3)", xticks=[2], yticks=[-4, 4],
           over=0.2, zero="")
    b.region([(0, 1), (1, 1), (1, 2), (0, 2)], color="accent", edge="accent", width=0.6)
    for x, y, inside in zip(Y1, Y3, IN):
        if -3.5 <= x <= 3.5 and -5 <= y <= 5:
            b.point((float(x), float(y)), color="accent" if inside else "muted", r=0.6 if not inside else 0.9)
    b.caption = r"$400$ pairs and the base of $A$"
