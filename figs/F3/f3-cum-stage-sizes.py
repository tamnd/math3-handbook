"""F3, Chapter 10, fig:cum-stage-sizes. The sizes of the stages V_2 to V_5 on a doubly logarithmic scale.

|V_n| = t(n) with t(0) = 0 and t(n + 1) = 2^t(n). The plot shows log2 log2 |V_n| = 0, 1, 2, 4, and each point is
labelled with |V_n|.
"""

import math

from mhb.figlib import FULL, figure

T = [0, 1, 2, 4, 16, 65536]
PTS = [(n, math.log2(math.log2(T[n]))) for n in range(2, 6)]
assert [y for _, y in PTS] == [0, 1, 2, 4]

ALT = ("A plot with n from 2 to 5 on the horizontal axis and log2 log2 of the size of V_n on the vertical axis. The four "
       "points have heights 0, 1, 2 and 4 and are labelled 2, 4, 16 and 65536. A dashed line joins them, and its "
       "height doubles at each step from n = 3 on.")


@figure("f3-cum-stage-sizes", size=(FULL * 0.65, 2.2), alt=ALT)
def stage_sizes(c):
    c.axes(1.5, 5.6, 0, 4.6, xlabel="n", ylabel=r"\log_2 \log_2 |V_n|", xticks=[2, 3, 4, 5], yticks=[1, 2, 3, 4])
    c.polyline(PTS, color="accent", dash="dashed", width=0.6)
    for (n, y), lab in zip(PTS, ["2", "4", "16", "65536"]):
        c.point((n, y), r=1.8, color="accent")
        c.label((n, y), rf"|V_{n}| = {lab}", pos="left" if n == 5 else "above left", size="scriptsize")
