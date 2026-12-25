"""P4, Chapter 12, fig:ctm-dyadic. The first time tau at the level 1/2 and the next grid times of the meshes 2^-n.

The path has the mesh 1/1024 and comes from seed 89. The program checks the order of the grid times.
"""

import math

import numpy as np
from _ctm import thin, walk

from mhb.figlib import FULL, figure

H, N, LEVEL = 1 / 1024, 1229, 0.5
B = walk(np.random.default_rng(89), 1536, H)[:N + 1]
TAU = int(np.argmax(B >= LEVEL)) * H
GRID = [2.0 ** -n * (math.floor(2 ** n * TAU) + 1) for n in range(1, 5)]
assert B.max() >= LEVEL and GRID == [1, 0.75, 0.625, 0.5625] and GRID[3] > TAU > 0.5

ALT = ("A ragged path over the times from 0 to 1.2. A dot marks the first time at which it is at the height one half, "
       "a little after the time one half. Below the path are four rows of ticks. The distance of the ticks is halved "
       "from row to row. In each row a dot marks the first tick after that time, and the dots come closer to it from "
       "row to row.")


@figure("p4-ctm-dyadic", size=(FULL, 2.4), aspect="auto", alt=ALT)
def dyadic(c):
    end = N * H
    c.axes(0, end, -0.45, 0.85, xlabel="t", ylabel="B_t", xticks=[1], yticks=[0.5], over=0.04, zero="0", halo=True)
    c.path([(0, LEVEL), (end, LEVEL)], color="muted", width=0.5)
    c.curve(thin(H * np.arange(N + 1), B), color="series1", width=0.6)
    c.path([(TAU, LEVEL), (TAU, -1.62)], color="ink", width=0.6, dash="dashed")
    c.point((TAU, LEVEL), color="ink", r=1.8)
    for n, g in enumerate(GRID, start=1):
        y = -0.42 - 0.28 * n
        c.path([(0, y), (end, y)], color="muted", width=0.4)
        for k in range(int(end * 2 ** n) + 1):
            c.tick((k / 2 ** n, y), (0, 1), color="muted")
        c.point((g, y), color="series2", r=1.8)
        c.label((end, y), rf"\tau_{n}", pos="right", size="footnotesize", color="series2")
    c.label((TAU, -1.62), r"\tau", pos="below", size="footnotesize")
