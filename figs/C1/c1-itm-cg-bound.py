"""C1, Chapter 8, fig:itm-cg-bound. The error of CG against the Chebyshev bound, for two spectra with kappa = 1000.

Two diagonal matrices of order 500 with eigenvalues in [1, 1000]: spread evenly, and placed at the points
(1001 - 999 cos(pi (i - 1/2)/500))/2, which crowd at both ends like the Chebyshev points. b has all entries 1, so the
solution is x_i = 1/lambda_i. The program runs the Python copy of the Go function CG and plots the relative
A-norm error ||x - x_k||_A / ||x||_A against the bound 2 ((sqrt(kappa) - 1)/(sqrt(kappa) + 1))^k. It checks that
both errors stay below the bound, that the even spectrum falls below 1e-8 at least 30 steps before the bound does,
and that the Chebyshev spectrum stays within a factor 20 of the bound up to the step where the bound reaches 1e-8."""

import math

import numpy as np

from _c1 import logaxes
from _itm import cg
from mhb.figlib import WIDE, figure

N, KAPPA, K = 500, 1000.0, 320
SPECTRA = {
    "even": np.linspace(1, KAPPA, N),
    "cheb": np.array([(KAPPA + 1 - (KAPPA - 1) * math.cos(math.pi * (i + 0.5) / N)) / 2 for i in range(N)]),
}
Q = (math.sqrt(KAPPA) - 1) / (math.sqrt(KAPPA) + 1)
BOUND = [2 * Q ** k for k in range(K + 1)]
ERR = {}
for name, lam in SPECTRA.items():
    b = np.ones(N)
    x = b / lam
    xs, _ = cg(lambda v, lam=lam: lam * v, b, K, tol=1e-15)
    na = math.sqrt(x @ (lam * x))
    ERR[name] = [math.sqrt((x - y) @ (lam * (x - y))) / na for y in xs]


def first(seq, tol):
    return next(k for k, v in enumerate(seq) if v <= tol)


for name in ERR:
    assert all(e <= bd * (1 + 1e-9) for e, bd in zip(ERR[name], BOUND)), name
kb = first(BOUND, 1e-8)
assert first(ERR["even"], 1e-8) + 30 <= kb, (first(ERR["even"], 1e-8), kb)
assert all(ERR["cheb"][k] * 20 >= BOUND[k] for k in range(kb)), min(ERR["cheb"][k] / BOUND[k] for k in range(kb))

ALT = ("A plot of the relative error in the A-norm against the step, 0 to 320, on a scale of powers of ten. The "
       "dashed bound is a straight line from 2 down to about 10^-8 at step 300. The accent curve, for eigenvalues "
       "crowded at the ends of the interval, runs close below the bound. The black curve, for evenly spread "
       "eigenvalues, follows the bound at first and then bends down and falls much faster.")


@figure("c1-itm-cg-bound", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def bound(c):
    logaxes(c, 0, K, -12, 0.5, xlabel="k", xticks=[0, 100, 200, 300], yticks=[-12, -8, -4, 0], xlog=False,
            xticklabels=["0", "100", "200", "300"], over=0.2)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(BOUND)], color="muted", width=0.8, dash="dashed")
    for name, col in (("even", "ink"), ("cheb", "accent")):
        c.polyline([(k, math.log10(v)) for k, v in enumerate(ERR[name]) if v > 1e-12], color=col, width=1.0)
    c.label((200, math.log10(BOUND[200])), "bound", pos="above right", math=False, size="footnotesize",
            color="muted", gap=3)
    k = 120
    c.label((k, math.log10(ERR["even"][k])), "even spectrum", pos="left", math=False, size="footnotesize", gap=5)
    k = 240
    c.label((k, math.log10(ERR["cheb"][k])), "ends crowded", pos="below left", math=False, size="footnotesize",
            color="accent", gap=3)
