"""P4, Chapter 4, fig:mixt-distance. The distance d(t) of the lazy walk on the cycle of 20 states.

Panel (a) shows the law of X_t for three times, from the start 0. Panel (b) shows d(t) and the mixing time 38.
"""

import numpy as np
from _mixt import distance, lazy_cycle

from mhb.figlib import FULL, figure

N = 20
P = lazy_cycle(N)
D = distance(P, np.full(N, 1 / N), 100)
assert D[37] > 0.25 >= D[38] and f"{D[10]:.3f}" == "0.535" and f"{D[38]:.3f}" == "0.248"
LAWS = {t: np.linalg.matrix_power(P, t)[0] for t in (4, 38, 100)}
assert max(LAWS[4]) < 0.3

ALT = ("Panel a shows the law of the lazy walk on a cycle of 20 states after 4, 38 and 100 steps, on the positions "
       "from -10 to 10. The law after 4 steps is a narrow peak, the one after 38 steps is a low hill, and the one "
       "after 100 steps is almost flat at the height 0.05. Panel b shows the distance d(t), which falls from 0.95 "
       "and crosses the height one quarter at t = 38.")


@figure("p4-mixt-distance", size=(FULL, 2.0), panels=2, ratios=(1, 1.1), share=False, aspect="auto", alt=ALT)
def dist(a, b):
    a.axes(-10, 10, 0, 0.28, xlabel=r"y", ylabel=r"\mathbb{P}_0(X_t = y)", xticks=[-10, -5, 5, 10],
           yticks=[0.05, 0.1, 0.2], yticklabels=["", "", ""], over=0.02, zero="")
    for (t, law), col in zip(LAWS.items(), ("series1", "series2", "series3")):
        a.path([(y, law[y % N]) for y in range(-10, 11)], color=col, width=1.0)
    a.label((1.3, 0.21), r"t = 4", pos="right", color="series1", size="footnotesize")
    a.label((4.6, 0.073), r"t = 38", pos="above right", color="series2", size="footnotesize", gap=1)
    a.label((-9.8, 0.045), r"t = 100", pos="above", color="series3", size="footnotesize", gap=5)
    a.caption = r"the law from the start $0$"
    b.axes(0, 100, 0, 1, xlabel=r"t", ylabel=r"d(t)", xticks=[38, 100], yticks=[0.25, 0.5, 1],
           yticklabels=[r"\frac14", r"\frac12", "1"], over=0.05, zero="")
    b.path([(0, 0.25), (38, 0.25), (38, 0)], color="muted", width=0.6, dash="dashed")
    b.curve(list(enumerate(D)), color="ink", width=1.0)
    b.point((38, D[38]), color="ink", r=2.0)
    b.label((38, D[38]), r"t_{\mathrm{mix}}(\tfrac14) = 38", pos="above right", size="footnotesize", gap=4)
    b.caption = r"the largest distance over the starts"
