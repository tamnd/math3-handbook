"""P4, Chapter 10, fig:bmc-quadratic. Sums of squared steps on dyadic grids.

(a) The sums over [0, 1] for five paths with 2^16 steps, seeds 1 to 5, against the level n. (b) The sums over [0, t]
for the path of seed 1 on the grids of the levels 4 and 12, with the line t. The program checks that at the level 16 the
five sums lie between 0.992 and 0.999.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bmc import squares, thin, walk

PATHS = [walk(s, 16) for s in range(1, 6)]
Q = [squares(b) for b in PATHS]
assert all(0.9915 < q[16] < 0.9995 for q in Q)
TOP = 4.4
assert max(float(q.max()) for q in Q) < TOP

ALT = ("Two panels. In the first one five broken lines start at different heights and come together near the dashed "
       "height 1 as n grows to 16. In the second one a staircase with 16 steps ends at the height 0.49, under the "
       "dashed line from 0 to 1, and a fine curve follows this line closely.")


@figure("p4-bmc-quadratic", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def quadratic(a, b):
    a.axes(0, 16, 0, TOP, xlabel="n", ylabel="Q_n", xticks=[4, 8, 12, 16], yticks=[1, 2, 3, 4], over=0.6)
    a.path([(0, 1), (16, 1)], color="muted", width=0.6, dash="dashed")
    for q in Q:
        a.path([(n, round(float(v), 4)) for n, v in enumerate(q)], color="series1", width=0.7)
        for n, v in enumerate(q):
            a.point((n, round(float(v), 4)), color="series1", r=0.8)
    b.axes(0, 1, 0, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.04)
    b.path([(0, 0), (1, 1)], color="muted", width=0.6, dash="dashed")
    path = PATHS[0]
    for n, col in ((4, "series1"), (12, "series2")):
        s = np.concatenate([[0.0], np.cumsum(np.diff(path[::2 ** (16 - n)]) ** 2)])
        assert s.max() < 1.2
        t = np.linspace(0, 1, len(s))
        if n == 4:
            pts = [(0.0, 0.0)]
            for i in range(1, len(s)):
                pts += [(float(t[i]), round(float(s[i - 1]), 4)), (float(t[i]), round(float(s[i]), 4))]
        else:
            pts = thin(t, s, 150)
        b.path(pts, color=col, width=0.9)
    b.label((0.04, 1.02 * 1.2 - 0.05), "$n = 4$", pos="right", size="footnotesize", color="series1", math=False)
    b.label((0.04, 0.88 * 1.2 - 0.05), "$n = 12$", pos="right", size="footnotesize", color="series2", math=False)
