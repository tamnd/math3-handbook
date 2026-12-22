"""P4, Chapter 11, fig:bpth-increase. A point of increase on a coarse grid that is lost on a finer grid.

The path has 2^12 steps. On the grid of mesh 2^-5 the time 18/32 is the only point of increase, and on the grid of mesh
2^-12 there is none. The program checks both.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import walk

PATH = walk(1617, 12)
N = len(PATH) - 1
assert -0.9 < PATH.min() and PATH.max() < 0.95


def increase(b):
    """The k with b[i] <= b[k] for i <= k and b[k] <= b[j] for j >= k."""
    return np.flatnonzero((np.maximum.accumulate(b) <= b) & (np.minimum.accumulate(b[::-1])[::-1] >= b))


assert increase(PATH[::128]).tolist() == [18] and len(PATH[::128]) == 33 and len(increase(PATH)) == 0
K = 18 * 128
LEVEL = float(PATH[K])
assert PATH[:K].max() > LEVEL + 0.1 and PATH[K:].min() < LEVEL - 0.1

ALT = ("Two panels with the same random path over the times from 0 to 1 and a dashed horizontal line through its value at "
       "the marked time 0.5625. In the first panel the path has 32 pieces. It lies below the line before the marked "
       "time and above it afterwards. In the second panel the path has 4096 pieces. It rises above "
       "the line before the marked time and falls below it afterwards, and these parts are "
       "thick and have a second colour.")


@figure("p4-bpth-increase", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def points(*panels):
    for c, n in zip(panels, (5, 12)):
        b = PATH[::2 ** (12 - n)]
        c.axes(0, 1, -1, 1, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], over=0.1, origin=(0, -1), zero="")
        pts = [(k / 2 ** n, round(float(y), 5)) for k, y in enumerate(b)]
        if n == 12:
            pts = pts[::4]
        c.path([(0, LEVEL), (1, LEVEL)], color="ink", width=0.6, dash="dashed")
        c.path(pts, color="series1", width=0.9 if n == 5 else 0.4)
        if n == 12:
            for part, clip in ((range(1, K), np.maximum), (range(K + 1, N), np.minimum)):
                wrong = [k for k in part if clip(PATH[k], LEVEL) != LEVEL]
                for run in np.split(wrong, np.flatnonzero(np.diff(wrong) > 1) + 1):
                    ends = range(int(run[0]) - 1, int(run[-1]) + 2)
                    c.path([(round(k / N, 5), round(float(clip(PATH[k], LEVEL)), 5)) for k in ends], color="series2",
                           width=1.1)
        c.point((K / N, LEVEL), color="ink", r=1.8)
        c.caption = f"mesh $2^{{-{n}}}$"
