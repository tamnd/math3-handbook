"""P4, Chapter 12, fig:ctm-opening. Six paths of B_t - t/2 up to the exit from (-2, 1).

The mesh is 1/500 and the generator has seed 7. The program checks the two counts of the caption.
"""

import math

import numpy as np
from _ctm import thin

from mhb.figlib import FULL, figure

H, N = 1 / 500, 8000
rng = np.random.default_rng(7)
PATHS = []
for _ in range(6):
    x = np.concatenate([[0.0], np.cumsum(-H / 2 + math.sqrt(H) * rng.standard_normal(N))])
    out = (x >= 1) | (x <= -2)
    assert out.any()
    PATHS.append(x[:int(np.argmax(out)) + 1])
TOP = [p for p in PATHS if p[-1] >= 1]
assert len(TOP) == 2 and max(len(p) - 1 for p in PATHS) * H < 4

ALT = ("Six ragged paths that start at height 0, with time on the horizontal axis from 0 to 4. Horizontal lines are at "
       "the heights 1 and -2, and a dashed line falls slowly from 0. Two paths end in a dot on the upper line, before "
       "the time 1. Four paths end in a dot on the lower line, the last one shortly before the time 4.")


@figure("p4-ctm-opening", size=(FULL, 2.1), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 4.1, -2.25, 1.25, xlabel="t", ylabel="X_t", xticks=[1, 2, 3, 4], yticks=[-2, -1, 1], over=0.12, zero="",
           halo=True)
    for y in (1, -2):
        c.path([(0, y), (4.1, y)], color="ink", width=0.8)
    for p in PATHS:
        up = p[-1] >= 1
        c.curve(thin(H * np.arange(len(p)), p, cols=max(40, len(p) // 8)), color="series1" if up else "series2",
                width=0.5)
    c.path([(0, 0), (4, -2)], color="ink", width=0.8, dash="dashed")
    for p in PATHS:
        up = p[-1] >= 1
        c.point(((len(p) - 1) * H, 1 if up else -2), color="series1" if up else "series2", r=1.8)
