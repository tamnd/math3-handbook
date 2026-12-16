"""C1, Chapter 8, fig:itm-clusters. CG on clustered eigenvalues.

Two diagonal matrices of order 400 with kappa = 100: (a) the eigenvalues spread evenly over [1, 100]; (b) 390
eigenvalues spread evenly over [1, 1.2] and 10 outliers spread geometrically over [5, 100]. b has all entries 1.
The program runs the Python copy of CG and plots the relative A-norm error. It checks that (b) falls below 1e-8
by step 20 and (a) not before step 50."""

import math

import numpy as np

from _c1 import logaxes
from _itm import cg
from mhb.figlib import WIDE, figure

N, K = 400, 80
SPECTRA = {
    "spread": np.linspace(1, 100, N),
    "cluster": np.concatenate((np.linspace(1, 1.2, N - 10), np.geomspace(5, 100, 10))),
}
ERR = {}
for name, lam in SPECTRA.items():
    b = np.ones(N)
    x = b / lam
    xs, _ = cg(lambda v, lam=lam: lam * v, b, K, tol=1e-15)
    na = math.sqrt(x @ (lam * x))
    ERR[name] = [math.sqrt((x - y) @ (lam * (x - y))) / na for y in xs]


def first(seq, tol):
    return next((k for k, v in enumerate(seq) if v <= tol), None)


assert first(ERR["cluster"], 1e-8) <= 20, first(ERR["cluster"], 1e-8)
assert first(ERR["spread"], 1e-8) is None or first(ERR["spread"], 1e-8) >= 50, first(ERR["spread"], 1e-8)

ALT = ("A plot of the relative A-norm error of conjugate gradients against the step, 0 to 80, on a scale of "
       "powers of ten. The black curve, for eigenvalues spread over [1, 100], falls steadily and reaches about "
       "10^-8 at step 80. The accent curve, for a tight cluster near 1 and ten outliers, falls slowly for about ten steps, "
       "while CG removes the outliers, and then drops steeply below 10^-8 before step 20.")


@figure("c1-itm-clusters", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def clusters(c):
    logaxes(c, 0, K, -14, 0.3, xlabel="k", xticks=[0, 20, 40, 60, 80], yticks=[-12, -8, -4, 0], xlog=False,
            xticklabels=["0", "20", "40", "60", "80"], over=0.2)
    for name, col in (("spread", "ink"), ("cluster", "accent")):
        c.polyline([(k, math.log10(v)) for k, v in enumerate(ERR[name]) if v > 1e-14], color=col, width=1.0)
    k = 40
    c.label((k, math.log10(ERR["spread"][k])), "spread over [1, 100]", pos="above right", math=False,
            size="footnotesize", gap=4)
    k = 14
    c.label((k, math.log10(ERR["cluster"][k])), "cluster and 10 outliers", pos="right", math=False,
            size="footnotesize", color="accent", gap=5)
