"""P6, Chapter 12, fig:fkac-exit. The exit from the unit disk.

The paths of MeanExit (examples/P6/feynmankac) with the seed 123: planar Brownian paths in steps of length
h = 2.5e-5, each step with two normals, until x^2 + y^2 >= 1, one path after the other from one Source. (a) The first
five paths from 0, each up to its exit, with every eighth point drawn, and the first point outside the disk as a dot;
these dots lie within 0.013 of the unit circle. (b) The mean exit time (1 - r^2)/2 from the point at the distance r
from the center, and the estimates of ex:fkac-disk from 4000 paths at r = 0 and r = 0.5, with bars of two standard
errors. The program checks the means 0.4990 and 0.3737 and the standard errors 0.0055 and 0.0054.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _fkac import curve, disk_exit

H, PATHS = 2.5e-5, 4000
T0, PATHS0 = disk_exit(123, 0.0, H, PATHS, keep=5)
T5, _ = disk_exit(123, 0.5, H, PATHS)
EST = []
for r, t in ((0.0, T0), (0.5, T5)):
    EST.append((r, float(t.mean()), math.sqrt(((t * t).mean() - t.mean() ** 2) / PATHS)))

assert abs(EST[0][1] - 0.4990) < 5e-5 and abs(EST[0][2] - 0.0055) < 5e-5
assert abs(EST[1][1] - 0.3737) < 5e-5 and abs(EST[1][2] - 0.0054) < 5e-5
assert all(1 <= math.hypot(*p[-1]) < 1.013 for p in PATHS0)

ALT = ("Two panels. The first one shows the unit circle and five ragged paths from its center, each in its own "
       "colour, that wander inside the disk and stop where they first reach the circle, with a dot there. The "
       "second one shows a decreasing curve over r from 0 to 1, from 1/2 at r = 0 down to 0 at r = 1, and two dots "
       "with short vertical bars at r = 0 and r = 0.5 that lie on the curve.")


@figure("p6-fkac-exit", size=(FULL, 2.3), panels=2, share=False, aspect="equal", ratios=(1, 1.3), alt=ALT)
def exit_disk(a, b):
    a.circle((0, 0), 1, color="ink", width=0.6)
    a.segment((-0.04, 0), (0.04, 0), color="ink", width=0.5)
    a.segment((0, -0.04), (0, 0.04), color="ink", width=0.5)
    for i, p in enumerate(PATHS0):
        pts = np.concatenate([p[::8], p[-1:]])
        a.curve([(round(float(x), 3), round(float(y), 3)) for x, y in pts], color=f"series{i + 1}", width=0.35)
    for i, p in enumerate(PATHS0):
        a.point((round(float(p[-1][0]), 4), round(float(p[-1][1]), 4)), color=f"series{i + 1}", r=1.6)
    a.view(-1.08, 1.08, -1.08, 1.08)
    b.axes(0, 1, 0, 0.55, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[0.25, 0.5], over=0.04, zero="0")
    b.curve(curve(lambda r: (1 - r * r) / 2, 0, 1, 200), color="series1", width=1.0)
    for r, m, s in EST:
        lo, hi = round(m - 2 * s, 4), round(m + 2 * s, 4)
        b.segment((r, lo), (r, hi), color="series2", width=0.6)
        for y in (lo, hi):
            b.segment((r - 0.015, y), (r + 0.015, y), color="series2", width=0.6)
        b.point((r, round(m, 4)), color="series2", r=1.3)
