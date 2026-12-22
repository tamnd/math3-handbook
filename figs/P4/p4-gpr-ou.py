"""P4, Chapter 9, fig:gpr-ou. Three simulated paths of the Ornstein-Uhlenbeck process, numpy seed 4.

sigma = lambda = 1, with the exact step of the text at the distance 0.02 on [0, 6], from 4, 0 and -4. The dashed
curves are the means 4 exp(-t) and -4 exp(-t). The band is -1.96 to 1.96. The program checks exp(-3) = 0.05.
"""

import math

import numpy as np

from _gpr import band, pts
from mhb.figlib import FULL, figure

H, N, STARTS = 0.02, 300, (4.0, 0.0, -4.0)
Z = np.random.default_rng(4).standard_normal((3, N))
T = np.arange(N + 1) * H
RHO, SD = math.exp(-H), math.sqrt(1 - math.exp(-2 * H))
PATHS = []
for x, z in zip(STARTS, Z):
    path = [x]
    for v in z:
        path.append(RHO * path[-1] + SD * float(v))
    PATHS.append(path)
assert round(math.exp(-3), 2) == 0.05
TOP = max(abs(x) for p in PATHS for x in p)
assert TOP < 4.6

ALT = ("Three rough paths on [0, 6] that start at 4, 0 and -4. The outer two move toward 0 along two dashed curves. "
       "After the time 3 all three are for the most part inside a shaded band from -1.96 to 1.96.")


@figure("p4-gpr-ou", size=(FULL, 2.4), aspect="auto", alt=ALT)
def ou(c):
    c.axes(0, 6.2, -4.8, 4.8, xlabel="t", ylabel="X_t", xticks=[0, 1, 2, 3, 4, 5, 6],
           yticks=[-4, -2, 0, 2, 4], over=0.12, origin=(0, -4.8), zero="")
    c.region(band([0, 6], [-1.96, -1.96], [1.96, 1.96]), color="muted", k=0.85)
    for s in (4, -4):
        c.curve(pts(T, s * np.exp(-T)), color="ink", width=0.7, dash="dashed")
    for i, p in enumerate(PATHS):
        c.curve(pts(T, p), color=f"series{i + 1}", width=0.7)
