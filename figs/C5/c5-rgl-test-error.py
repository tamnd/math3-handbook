"""C5, Chapter 4, fig:rgl-test-error. The mean squared error over the 400 test wines (seed 4) of ridge regression
and of the lasso, fitted to the 1199 training wines, against the weight on a logarithmic scale that falls to the
right. Ridge: lam = 10^(k/20) for k = -40, ..., 120. Lasso: the grid of 100 weights from lam_max down to
lam_max / 1000. The dotted line is least squares, 0.436; predicting the training mean gives 0.635. The program
checks the errors and the weights of the text."""

import numpy as np

from _rgl import Wines, grid
from mhb.figlib import FULL, figure

W = Wines()
RL = 10 ** (np.arange(-40, 121) / 20)
RE = np.array([W.test_error(W.ridge(l)) for l in RL])
LL = grid(W.lam_max, 1e-3, 100)
LP = W.path(LL)
LE = np.array([W.test_error(b) for b in LP])
LS = W.test_error(W.ls)
kr, kl = int(np.argmin(RE)), int(np.argmin(LE))
nz = np.flatnonzero(LP[kl])
assert kr == 87 and round(RE[kr], 3) == 0.430 and round(LS, 3) == 0.436
assert kl == 37 and round(LL[kl], 4) == 0.0298 and round(LE[kl], 3) == 0.432 and len(nz) == 6
assert [W.names[j] for j in nz] == ["volatile acidity", "chlorides", "total sulfur dioxide", "pH", "sulphates",
                                    "alcohol"]
assert round(W.test_error(np.zeros(11)), 3) == 0.635 and RE.max() < 0.64 and LE.max() < 0.64

ALT = ("Two panels of test error against the weight, which falls to the right on a logarithmic scale. Left, ridge: "
       "the error falls from 0.63 at lam = 10^6 to its least value 0.430 at lam = 224 and rises a little to the "
       "least squares value 0.436. Right, the lasso: the error falls from 0.64 at lam_max to 0.432 at "
       "lam = 0.030, with six measurements, and ends near 0.436.")


@figure("c5-rgl-test-error", size=(FULL, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def test_error(a, b):
    a.axes(-6, 2.4, 0.42, 0.65, xlabel=r"\lambda", ylabel="", xticks=[-6, -4, -2, 0, 2],
           xticklabels=["10^{6}", "10^{4}", "10^{2}", "1", "10^{-2}"], yticks=[0.45, 0.5, 0.55, 0.6, 0.65],
           origin=(-6, 0.42), zero="", over=0.01)
    a.path([(-6, LS), (2, LS)], color="muted", width=0.6, dash="dotted")
    a.path(list(zip(-np.log10(RL), RE)), color="series1", width=1.0)
    a.point((-np.log10(RL[kr]), RE[kr]), color="series1", r=1.8)
    a.caption = "ridge"
    x = -np.log10(LL)
    b.axes(x[0], x[-1] + 0.15, 0.42, 0.65, xlabel=r"\lambda", ylabel="", xticks=[1, 2, 3],
           xticklabels=["10^{-1}", "10^{-2}", "10^{-3}"], yticks=[0.45, 0.5, 0.55, 0.6, 0.65],
           origin=(x[0], 0.42), zero="", over=0.01)
    b.path([(x[0], LS), (x[-1], LS)], color="muted", width=0.6, dash="dotted")
    b.path(list(zip(x, LE)), color="series2", width=1.0)
    b.point((x[kl], LE[kl]), color="series2", r=1.8)
    b.caption = "lasso"
