"""P4, Chapter 12, fig:ctm-reflection. A path and its reflection after the first time at the level 1.

The path has 1024 steps on [0, 1] and comes from seed 32. The program checks that the two end values have the mean 1.
"""

import numpy as np
from _ctm import thin, walk

from mhb.figlib import FULL, figure

N = 1024
B = walk(np.random.default_rng(32), N, 1 / N)
K = int(np.argmax(B >= 1))
R = np.where(np.arange(N + 1) <= K, B, 2 - B)
assert B[K] >= 1 and abs(K / N - 0.422) < 1e-3 and B[-1] < 1 and abs(B[-1] + R[-1] - 2) < 1e-12

ALT = ("A ragged path starts at 0, reaches the height a at a marked time T_a before the middle, and ends at a point "
       "x near the height 0. From the marked time on a second path is the mirror image of the first one in the "
       "horizontal line at the height a. It ends at the height 2a - x.")


@figure("p4-ctm-reflection", size=(FULL, 2.3), aspect="auto", alt=ALT)
def reflection(c):
    t = np.arange(N + 1) / N
    x = float(B[-1])
    c.axes(0, 1.02, -0.4, 2.3, xlabel="t", ylabel="", xticks=[], yticks=[1], yticklabels=["a"], over=0.04, zero="",
           halo=True)
    c.path([(0, 1), (1.02, 1)], color="ink", width=0.6)
    c.curve(thin(t[:K + 1], B[:K + 1]), color="series1", width=0.7)
    c.curve(thin(t[K:], R[K:]), color="series2", width=0.6)
    c.curve(thin(t[K:], B[K:]), color="series1", width=0.7)
    c.path([(K / N, 0), (K / N, 1)], color="muted", width=0.5, dash="dashed")
    c.point((K / N, 1), color="ink", r=1.8)
    c.label((K / N, 0), "T_a", pos="below", size="footnotesize", halo=True)
    c.point((1, x), color="series1", r=1.8)
    c.point((1, 2 - x), color="series2", r=1.8)
    c.label((1, x), "x", pos="below right", size="footnotesize", color="series1", halo=True)
    c.label((1, 2 - x), "2a - x", pos="right", size="footnotesize", color="series2")
