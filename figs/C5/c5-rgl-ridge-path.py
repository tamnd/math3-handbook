"""C5, Chapter 4, fig:rgl-ridge-path. The ridge coefficients of the 1199 standardized training wines against the
effective degrees of freedom df(lam) = sum_j d_j^2 / (d_j^2 + lam), for lam from 10^7 (df near 0) down to 10^-3
(df near 11, least squares). Five measurements have colours; the others are grey. The dashed line is the weight
lam = 10^2.35 with the least test error. The program checks the numbers of the text."""

import numpy as np

from _rgl import Wines
from mhb.figlib import FULL, figure

W = Wines()
LAMS = 10 ** np.linspace(7, -3, 401)
DF = np.array([W.df(l) for l in LAMS])
PATH = np.array([W.ridge(l) for l in LAMS])
BEST = 10 ** 2.35
ix = {s: i for i, s in enumerate(W.names)}
SHOW = [("alcohol", "series1"), ("volatile acidity", "series2"), ("sulphates", "series3"),
        ("density", "series4"), ("fixed acidity", "series5")]
RB = W.ridge(BEST)
assert np.all(np.diff(DF) > 0) and DF[0] < 0.01 and DF[-1] > 10.9999
assert round(W.df(BEST), 2) == 8.07 and round(W.test_error(RB), 3) == 0.430
assert [round(RB[ix[s]], 3) for s in ("alcohol", "density", "fixed acidity")] == [0.247, -0.058, 0.049]
assert round(W.d[0] ** 2) == 3707 and round(W.d[-1] ** 2, 1) == 71.9 and round(W.d[0] / W.d[-1], 2) == 7.18

ALT = ("Eleven curves of ridge coefficients against the effective degrees of freedom from 0 to 11. All start at 0 "
       "on the left and fan out to the least squares values on the right. Alcohol rises to 0.32, sulphates to 0.17 "
       "and volatile acidity falls to -0.20. Density first falls to about -0.06 and then comes back to -0.01 near "
       "11. A dashed line marks 8.07 degrees of freedom, the weight with the least test error.")


@figure("c5-rgl-ridge-path", size=(FULL, 2.6), aspect="auto", alt=ALT)
def ridge_path(c):
    c.axes(0, 12.9, -0.22, 0.34, xlabel=r"\operatorname{df}(\lambda)", ylabel="", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3], origin=(0, -0.22), zero="", over=0.03)
    c.path([(0, 0), (11, 0)], color="light", width=0.5)
    c.path([(W.df(BEST), -0.22), (W.df(BEST), 0.34)], color="muted", width=0.5, dash="dashed")
    colour = dict(SHOW)
    for j, name in enumerate(W.names):
        if name not in colour:
            c.path(list(zip(DF, PATH[:, j])), color="muted", width=0.6)
    for name, col in SHOW:
        j = ix[name]
        c.path(list(zip(DF, PATH[:, j])), color=col, width=1.0)
    for name, col in SHOW:
        j = ix[name]
        if name == "density":
            k = int(np.argmin(PATH[:, j]))
            c.text((DF[k], PATH[k, j]), name, pos="below", size="footnotesize", color=col, halo=True)
        elif name == "fixed acidity":
            k = int(np.argmax(PATH[:, j]))
            c.text((DF[k], PATH[k, j]), name, pos="above", size="footnotesize", color=col, halo=True)
        else:
            c.text((DF[-1], PATH[-1, j]), name, pos="right", size="footnotesize", color=col)
