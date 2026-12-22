"""P4, Chapter 3, fig:drift-opening. The queue X' = max(X - 1, 0) + A for three rates of arrival.

One path of 10^4 steps from 0 for each of rho = 0.8, 1 and 1.2, from numpy seed 31 (one generator for the three
paths, in this order). The vertical scales of the panels differ. The program checks the numbers that the text quotes:
the largest queue of each path and the time at which each path is at 0 for the last time.
"""

import numpy as np

from _drift import envelope, queue
from mhb.figlib import FULL, figure

STEPS = 10000
RHO = [0.8, 1.0, 1.2]
rng = np.random.default_rng(31)
PATHS = [queue(rng, r, STEPS) for r in RHO]
TOP = [int(x.max()) for x in PATHS]
LAST = [int(np.flatnonzero(x == 0)[-1]) for x in PATHS]
FRAC = [float((x == 0).mean()) for x in PATHS]

assert TOP == [18, 172, 1900] and LAST == [9993, 611, 0] and [int(x[-1]) for x in PATHS] == [1, 145, 1899]
assert abs(FRAC[0] - 0.2) < 0.005

if __name__ == "__main__":
    print("largest", TOP, "last zero", LAST, "fraction at 0", FRAC, "end", [int(x[-1]) for x in PATHS])

ALT = ("Three panels with a path of 10000 steps each. (a) rho = 0.8: short spikes from 0 that fall back at once. "
       "(b) rho = 1: long hills up to 172, with no return to 0 after step 611. (c) rho = 1.2: a path that rises "
       "along a straight line of slope 0.2 to 1899.")


def draw(c, x, top, yt, col):
    c.axes(0, STEPS, 0, top, xlabel="n", ylabel="X_n", xticks=[5000, 10000], xticklabels=["5000", "10^4"],
           yticks=yt, over=0.08 * top, origin=(0, 0))
    c.curve(envelope(x, 220), color=col, width=0.5)


@figure("p4-drift-opening", size=(FULL, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def opening(a, b, c):
    draw(a, PATHS[0], 20, [10, 20], "series1")
    a.caption = r"$\rho = 0.8$"
    draw(b, PATHS[1], 200, [50, 100, 150, 200], "series2")
    b.caption = r"$\rho = 1$"
    draw(c, PATHS[2], 2200, [1000, 2000], "series3")
    c.caption = r"$\rho = 1.2$"
