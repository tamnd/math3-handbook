"""C5, Chapter 12, fig:mcp-error. The relative error on the hidden entries of the digits against the fraction of
entries observed, for the column means of the observed entries and for soft-impute at the last of the 14 penalties
of the path. The masks have seed 12. The program checks the soft-impute errors 0.458, 0.406 and 0.366 at the
fractions 0.3, 0.5 and 0.7, and that the column means stay between 0.55 and 0.561."""

import numpy as np

from _mcp import centre, digits, grid, mask, path, rel
from mhb.figlib import WIDE, figure

X, _ = digits()
FRACS = [k / 10 for k in range(1, 10)]
SOFT, MEAN = [], []
for f in FRACS:
    M = mask(12, X.shape, f)
    mu, Y = centre(X, M)
    SOFT.append(rel(path(Y, M, grid(Y, M))[-1] + mu, X, ~M))
    MEAN.append(rel(np.broadcast_to(mu, X.shape), X, ~M))
assert [round(SOFT[k], 3) for k in (2, 4, 6)] == [0.458, 0.406, 0.366]
assert round(SOFT[0], 2) == 0.53 and round(SOFT[-1], 2) == 0.33
assert all(0.55 <= m <= 0.561 for m in MEAN)
assert all(a > b for a, b in zip(SOFT, SOFT[1:]))

ALT = ("Two curves over the fraction observed from 0.1 to 0.9, with the relative error from 0.3 to 0.6 up. The "
       "column means give a flat line near 0.555. Soft-impute starts at 0.53 for the fraction 0.1 and falls steadily "
       "to 0.33 at 0.9.")


@figure("c5-mcp-error", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def error(c):
    c.axes(0, 1.0, 0.3, 0.6, xlabel=r"\text{fraction observed}", ylabel=r"\text{relative error}",
           xticks=[0.1, 0.3, 0.5, 0.7, 0.9], yticks=[0.3, 0.4, 0.5, 0.6], origin=(0, 0.3), zero="", over=0.05)
    for ys, col, dash, name in ((MEAN, "series2", "dashed", "column means"), (SOFT, "series1", "solid", "soft-impute")):
        pts = list(zip(FRACS, ys))
        c.curve(pts, color=col, width=1.0, dash=dash)
        for p in pts:
            c.point(p, color=col, r=1.2)
    c.text((0.9, MEAN[-1]), "column means", pos="above left", color="series2", size="scriptsize")
    c.text((0.5, SOFT[4]), "soft-impute", pos="below left", color="series1", size="scriptsize")
