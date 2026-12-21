"""C5, Chapter 4, fig:rgl-shrink. The shrink factors d_j^2 / (d_j^2 + lam) of ridge regression along the 11
principal directions of the standardized training wines, for lam = 100, 10^2.35 (the weight with the least test
error) and 1000. The program checks the singular values and the factors of the text."""

import numpy as np

from _rgl import Wines
from mhb.figlib import FULL, figure

W = Wines()
D2 = W.d ** 2
LAMS = [(100.0, "series1", "solid"), (10 ** 2.35, "series2", "dashed"), (1000.0, "series3", "dotted")]
F = {lam: D2 / (D2 + lam) for lam, _, _ in LAMS}
assert np.all(np.diff(D2) < 0)
assert round(F[10 ** 2.35][0], 3) == 0.943 and round(F[10 ** 2.35][-1], 3) == 0.243
assert round(F[1000.0][-1], 3) == 0.067 and round(F[100.0][-1], 3) == 0.418
assert round(W.df(100.0), 2) == 9.24 and round(W.df(1000.0), 2) == 4.99

ALT = ("Three broken lines over the principal directions 1 to 11 of the wines, with the shrink factor from 0 to 1 "
       "on the vertical axis. Each line falls from left to right. For lam = 100 it falls from 0.97 to 0.42, for the "
       "chosen weight 224 from 0.94 to 0.24, and for lam = 1000 from 0.79 to 0.07.")


@figure("c5-rgl-shrink", size=(FULL, 2.3), aspect="auto", alt=ALT)
def shrink(c):
    c.axes(0.5, 11.5, 0, 1.0, xlabel="j", ylabel="", xticks=list(range(1, 12)), yticks=[0.25, 0.5, 0.75, 1],
           origin=(0.5, 0), zero="0", over=0.4)
    names = {100.0: r"\lambda = 100", 10 ** 2.35: r"\lambda = 224", 1000.0: r"\lambda = 1000"}
    for lam, col, dash in LAMS:
        pts = list(zip(range(1, 12), F[lam]))
        c.path(pts, color=col, width=0.9, dash=dash)
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.label(pts[-1], names[lam], pos="right", size="footnotesize", color=col)
