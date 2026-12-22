"""P4, Chapter 5, fig:ppp-marks. Points in time with marks as heights.

Panel (a): a simulated Poisson process of rate 2 on [0, 20] with independent exponential marks of mean 1, numpy seed
4. Panel (b): the 457 earthquakes of examples/P4/data/earthquakes-m7.csv with their magnitudes; those of magnitude 8
or more are larger. The program checks that 30 have a magnitude of 8 or more and that the largest is 9.1.
"""

import numpy as np

from _ppp import quakes
from mhb.figlib import FULL, figure

rng = np.random.default_rng(4)
n = rng.poisson(40)
X, Y = np.sort(20 * rng.random(n)), rng.exponential(1.0, n)
T, M = quakes()
assert sum(m >= 8 for m in M) == 30 and max(M) == 9.1 and min(M) == 7.0
TOP = float(Y.max())
assert TOP < 6

ALT = (f"Two panels. (a) {n} vertical bars at random times between 0 and 20, with a dot at the top of each, most of "
       "them lower than 2. (b) Dots for 457 earthquakes from 1990 to 2019 at the heights of their magnitudes, most "
       "of them near 7. The 30 larger dots have magnitudes from 8 to 9.1.")


@figure("p4-ppp-marks", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def marks(a, b):
    a.axes(0, 21, 0, 1.12 * TOP, xlabel="x", ylabel="y", xticks=[0, 10, 20], yticks=range(1, int(TOP) + 1),
           over=0.3, origin=(0, 0), zero="")
    for x, y in zip(X, Y):
        a.segment((float(x), 0), (float(x), float(y)), color="series1", width=0.6)
        a.point((float(x), float(y)), color="series1", r=1.4)
    b.axes(1989, 2021.5, 6.85, 9.35, xlabel="", ylabel="", xticks=[1990, 2000, 2010, 2020], yticks=[7, 8, 9],
           over=0.05, origin=(1989, 6.85), zero="")
    for t, m in zip(T, M):
        if m < 8:
            b.point((t, m), color="series1", r=0.8)
    for t, m in zip(T, M):
        if m >= 8:
            b.point((t, m), color="series2", r=1.9)
