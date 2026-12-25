"""P7, Chapter 1, fig:smod-null-sets. The uniform laws on (theta - 1/2, theta + 1/2), and a mixture of five of them.

The supports of the laws with theta = 0, 1, 2, 3, 4 cover the interval from -1/2 to 9/2 up to six end points. The program
checks this on a grid, and checks that each support of the family lies in this interval.
"""

import numpy as np

from mhb.figlib import FULL, figure

FIVE = [0, 1, 2, 3, 4]
ALL = np.linspace(0, 4, 33)
GRID = np.linspace(-0.5, 4.5, 5001)
covered = np.zeros(len(GRID), dtype=bool)
for t in FIVE:
    covered |= (GRID > t - 0.5 + 1e-9) & (GRID < t + 0.5 - 1e-9)
assert np.count_nonzero(~covered) == 6
assert ALL.min() - 0.5 >= GRID[0] - 1e-12 and ALL.max() + 0.5 <= GRID[-1] + 1e-12
HEIGHT = 1 / len(FIVE)
assert abs(HEIGHT * (GRID[-1] - GRID[0]) - 1) < 1e-12

ALT = ("(a) Many thin horizontal segments of length 1. The segment at the height theta runs from theta minus one half to "
       "theta plus one half, so the segments climb to the right. Five thick segments at the heights 0, 1, 2, 3 and 4 "
       "cover the line from minus one half to four and a half without gaps. (b) A constant density of height one fifth "
       "on the same part of the line.")


@figure("p7-smod-null-sets", size=(0.95 * FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def null_sets(a, b):
    a.axes(-0.7, 4.7, 0, 4.2, xlabel="x", ylabel="\\theta", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], zero="", over=0.2)
    for t in ALL:
        a.segment((t - 0.5, t), (t + 0.5, t), color="muted", width=0.5)
    for t in FIVE:
        a.segment((t - 0.5, t), (t + 0.5, t), color="accent", width=2.2)
        for x in (t - 0.5, t + 0.5):
            a.segment((x, 0), (x, t), color="muted", width=0.35, dash="dashed")
    a.caption = "the supports"
    b.axes(-0.9, 4.7, 0, 0.3, xlabel="x", ylabel="", origin=(-0.9, 0), xticks=[0, 1, 2, 3, 4], yticks=[HEIGHT], yticklabels=["\\tfrac15"],
           zero="", over=0.02)
    b.region([(-0.5, 0), (4.5, 0), (4.5, HEIGHT), (-0.5, HEIGHT)], color="accent")
    b.segment((-0.5, HEIGHT), (4.5, HEIGHT), color="accent", width=1.3)
    for t in range(6):
        b.segment((t - 0.5, 0), (t - 0.5, HEIGHT), color="accent", width=0.5, dash="dashed")
    b.caption = "the mixture"
