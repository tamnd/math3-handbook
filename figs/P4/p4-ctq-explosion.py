"""P4, Chapter 6, fig:ctq-explosion. Eight paths of the pure birth chain with the rates n^2.

The holding times in n = 1, 2, ..., 20000 are independent with the laws Exp(n^2). The program draws the path of n on a
log scale up to n = 1000, for eight paths from one generator with numpy seed 5. The sum of all 20000 holding times stands
for the explosion time; the mean of the rest is below 1/20000. It checks the number of the paths that explode before the
time 2 and prints it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PATHS, STATES, TOP = 8, 20000, 1000
rng = np.random.default_rng(5)
N = np.arange(1, STATES + 1)
JUMPS = [np.cumsum(rng.exponential(1.0, STATES) / N ** 2.0) for _ in range(PATHS)]
ZETA = [float(j[-1]) for j in JUMPS]
EARLY = sum(z < 2 for z in ZETA)
END = 3.0
assert max(ZETA) < END and EARLY == 6 and min(abs(z - 2) for z in ZETA) > 0.01

if __name__ == "__main__":
    print("explosion times", ", ".join(f"{z:.3f}" for z in sorted(ZETA)), f"; {EARLY} before 2")

ALT = ("Eight step curves on a log scale from 1 to 1000. Each starts at 1, climbs slowly, and then turns upwards into a "
       "vertical line. A dotted vertical line marks the time at which each of them reaches infinity. "
       "Six of the eight lines are left of the time 2.")


@figure("p4-ctq-explosion", size=(FULL, 2.3), aspect="auto", alt=ALT)
def explosion(c):
    c.axes(0, END, 0, 3, xlabel="t", ylabel="X_t", xticks=[1, 2, 3], yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "10^2", "10^3"], over=0.15, origin=(0, 0))
    c.path([(2, 0), (2, 3)], color="light", width=0.8)
    cols = ["series1", "series2", "series3", "series4", "series5"]
    for i, (j, z) in enumerate(zip(JUMPS, ZETA)):
        pts = [(0.0, 0.0)]
        for n in range(1, 41):
            pts += [(float(j[n - 1]), math.log10(n)), (float(j[n - 1]), math.log10(n + 1))]
        for n in (60, 100, 200, 400, TOP):
            pts.append((float(j[n - 2]), math.log10(n)))
        c.path([(z, 0), (z, 3)], color=cols[i % 5], width=0.4, dash="dotted")
        c.curve(pts, color=cols[i % 5], width=0.8)
