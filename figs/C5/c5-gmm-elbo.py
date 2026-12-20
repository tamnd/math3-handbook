"""C5, Chapter 8, fig:gmm-elbo. EM on the 299 waits with k = 2, started by the k-means++ seeds of NewRng(1): the
weights 1/2, the means 84 and 50, and both variances 192.30 (the variance of the waits with divisor n). The solid
curve is the log-likelihood l as a function of the second mean mu_2 in [30, 90], with the other parameters fixed.
The dashed curve is the evidence lower bound F(q_0, theta) along the same line, with q_0 the responsibilities at the
start. The program checks l_0 = -1268.0754 at the start, that F <= l on the whole line with equality at mu_2 = 50,
that F is largest at the weighted mean 58.8063 of the M step, where l = -1232.4546, and the value -1184.2478 of the
full M step, which also moves the other parameters."""

import math

import numpy as np

from _gmm import Model, Rng, cholesky, estep, log_normal, loglik, mstep, start, waits
from mhb.figlib import FULL, figure

W = waits()
M0 = start(Rng(1), W, 2)
assert M0.mu[0, 0] == 84 and M0.mu[1, 0] == 50 and round(M0.S[0, 0, 0], 2) == 192.30
G0, L0 = estep(W, M0)
assert round(L0, 4) == -1268.0754
PART = float((G0[:, 1] * W[:, 0]).sum() / G0[:, 1].sum())
assert round(PART, 4) == 58.8063


def theta(mu):
    return Model(M0.w, [M0.mu[0], [mu]], M0.S)


def elbo(mu):
    th = theta(mu)
    return float(sum((G0[:, j] * (math.log(th.w[j]) + log_normal(W, th.mu[j], cholesky(th.S[j])) - np.log(G0[:, j])))
                     .sum() for j in range(2)))


assert round(loglik(W, theta(PART)), 4) == -1232.4546
assert round(loglik(W, mstep(W, G0)), 4) == -1184.2478
MUS = np.arange(30, 90 + 1e-9, 0.25)
ELL = [loglik(W, theta(m)) for m in MUS]
F = [elbo(m) for m in MUS]
assert all(f <= l + 1e-9 for f, l in zip(F, ELL))
assert abs(elbo(50) - L0) < 1e-8
assert abs(MUS[int(np.argmax(F))] - PART) < 0.25 and elbo(PART) > max(F) - 1e-9
assert min(F) > -1530 and max(ELL) < -1200
TOP, LTOP = elbo(PART), loglik(W, theta(PART))

ALT = ("Two curves against the second mean from 30 to 90. The solid curve, the log-likelihood, rises to a broad "
       "top near 65 and falls again. The dashed curve, the lower bound, is a narrower hill that lies below "
       "the solid curve everywhere and touches it at 50, the start. The top of the dashed hill is at 58.81, and a "
       "dotted line goes up from it to the solid curve, at -1232.45, higher than the start at -1268.08.")


@figure("c5-gmm-elbo", size=(FULL, 2.3), aspect="auto", alt=ALT)
def elbo_fig(c):
    c.axes(30, 90, -1530, -1200, xlabel=r"\mu_2", ylabel=r"\ell", xticks=[30, 40, 50, 60, 70, 80, 90],
           yticks=[-1500, -1400, -1300, -1200], origin=(30, -1530), zero="", over=2)
    c.path(list(zip(MUS, ELL)), color="series1", width=1.2)
    c.path(list(zip(MUS, F)), color="series2", width=1.0, dash="dashed")
    c.segment((PART, TOP), (PART, LTOP), color="ink", width=0.5, dash="dotted")
    c.point((50, L0), color="ink", r=1.8)
    c.point((PART, TOP), color="series2", r=1.6)
    c.point((PART, LTOP), color="series1", r=1.6)
    c.label((88, F[-9]), "F", pos="left", color="series2")
    c.label((84, ELL[-25]), r"\ell", pos="above right", color="series1")
