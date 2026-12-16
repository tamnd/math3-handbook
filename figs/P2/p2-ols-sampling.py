"""P2, Chapter 10, fig:ols-sampling (04-ols-moments.md). Thirty fits of one model.

The design is x = 1, ..., 10 with the model Y = 1 + 0.5 x + eps, eps standard normal (sigma = 1). Thirty responses
are drawn from numpy default_rng(4). Panel (a) draws the 30 least squares lines and the true line. Panel (b) plots
the 30 points (b0, b1) and the ellipse (b - beta)^T X^T X (b - beta) = 5.991 sigma^2, which holds a point with the
probability 0.95 by thm:ols-normal-inference. The program checks that Cov(b) = sigma^2 (X^T X)^{-1} has the
correlation -0.886 between b0 and b1, and that at least 26 of the 30 points lie inside the ellipse.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.arange(1.0, 11.0)
D = np.column_stack([np.ones(10), X])
BETA = np.array([1.0, 0.5])
G = D.T @ D
COV = np.linalg.inv(G)
CORR = COV[0, 1] / math.sqrt(COV[0, 0] * COV[1, 1])
assert abs(CORR + 0.886) < 5e-4
RNG = np.random.default_rng(4)
FITS = [np.linalg.solve(G, D.T @ (D @ BETA + RNG.standard_normal(10))) for _ in range(30)]
Q95 = -2 * math.log(0.05)  # the 0.95 point of chi^2(2)
INSIDE = sum((b - BETA) @ G @ (b - BETA) <= Q95 for b in FITS)
assert abs(Q95 - 5.991) < 1e-3 and INSIDE >= 26
print("inside", INSIDE, "sd", np.sqrt(np.diag(COV)).round(3))
W, V = np.linalg.eigh(COV)
ELLIPSE = [BETA + V @ (np.sqrt(Q95 * W) * np.array([math.cos(t), math.sin(t)]))
           for t in np.linspace(0, 2 * math.pi, 121)]
for p in ELLIPSE:
    assert abs((p - BETA) @ G @ (p - BETA) - Q95) < 1e-9

ALT = ("Two panels. (a) Thirty thin straight lines that fan out around a thick true line, closer together in the middle "
       "of the x range than at its ends. (b) Thirty points scattered along a tilted ellipse that falls from upper left "
       "to lower right, with the true pair of coefficients at its centre.")


@figure("p2-ols-sampling", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def sampling(a, b):
    a.axes(0, 11, 0, 8, xlabel="x", ylabel="y", xticks=[2, 4, 6, 8, 10], yticks=[2, 4, 6], over=0.5)
    for f in FITS:
        a.segment((0.5, f[0] + 0.5 * f[1]), (10.5, f[0] + 10.5 * f[1]), color="muted", width=style.CONSTR)
    a.segment((0.5, 1.25), (10.5, 6.25), color="accent", width=style.CURVE)
    a.caption = "30 fitted lines and the true line"
    b.axes(-1.5, 3.5, 0.15, 0.85, xlabel=r"\hat\beta_0", ylabel=r"\hat\beta_1", xticks=[-1, 0, 1, 2, 3],
           yticks=[0.2, 0.4, 0.6, 0.8], origin=(-1.5, 0.15), zero="", over=0.1)
    b.curve(ELLIPSE, color="accent", width=style.VECTOR)
    for f in FITS:
        b.point((f[0], f[1]), color="ink", r=1.3)
    b.point((1.0, 0.5), color="accent", r=2.0)
    b.caption = r"the 30 pairs $(\hat\beta_0, \hat\beta_1)$"
