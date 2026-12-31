"""C13, Chapter 3, fig:vred-compare. The work-normalized variance, the number of values of f times the variance of
the estimate, for the integrand prod_j e^(x_j)/(e - 1) on [0, 1]^d, d = 1, ..., 10, on a log scale. Crude, antithetic
pairs and the control x_1 + ... + x_d with beta* use the exact formulas
    sigma_d^2 = (1 + v)^d - 1,  sigma_d^2 + (e/(e - 1)^2)^d - 1,  sigma_d^2 - 12 d v^2,  with v = (3 - e)/(2(e - 1)).
Latin hypercube sampling uses n = 1024 and 400 replicates for each d >= 2, from numpy's generator with the seed
3800 + d. Checked: the Latin hypercube value lies within 20 per cent of the non-additive part sigma_d^2 - d v for each
d >= 2, and the four curves are in the order crude > antithetic > control for every d."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

E = math.e
V = (3 - E) / (2 * (E - 1))
CA = E / (E - 1) ** 2
DS = list(range(1, 11))
CRUDE = [(1 + V) ** d - 1 for d in DS]
ANTI = [(1 + V) ** d - 1 + CA ** d - 1 for d in DS]
CTRL = [(1 + V) ** d - 1 - 12 * d * V * V for d in DS]
N, REPS = 1024, 400


def latin(d, seed):
    rng = np.random.default_rng(seed)
    est = np.empty(REPS)
    for r in range(REPS):
        perm = np.stack([rng.permutation(N) for _ in range(d)], axis=1)
        x = (perm + rng.random((N, d))) / N
        est[r] = np.prod(np.exp(x) / (E - 1), axis=1).mean()
    return N * est.var(ddof=1)


LHS = {d: latin(d, 3800 + d) for d in DS[1:]}
for d in DS[1:]:
    rest = (1 + V) ** d - 1 - d * V
    assert abs(LHS[d] - rest) <= 0.2 * rest, (d, LHS[d], rest)
assert all(a > b > c for a, b, c in zip(CRUDE, ANTI, CTRL))

ALT = ("A plot of the work-normalized variance on a log scale from 0.001 to 2 against the dimension d from 1 to 10. "
       "Four curves rise with d: crude Monte Carlo on top, then antithetic pairs, then the control, and the Latin "
       "hypercube points lowest or close to the control. The gaps between the curves shrink as d grows.")


def ly(v):
    return math.log10(v)


@figure("c13-vred-compare", size=(FULL, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1, 10.6, -3, ly(2), xlabel="d", ylabel=r"n \operatorname{Var}", xticks=DS, yticks=[-3, -2, -1, 0],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(1, -3), over=0.1)
    for vals, col, name in ((CRUDE, "series2", r"\text{crude}"), (ANTI, "series1", r"\text{antithetic}"),
                            (CTRL, "series3", r"\text{control}")):
        pts = [(d, ly(v)) for d, v in zip(DS, vals) if v > 1e-3]
        c.polyline(pts, color=col, width=style.VECTOR)
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.label(pts[-1], name, pos="right", color=col, size="footnotesize")
    lp = [(d, ly(LHS[d])) for d in DS[1:]]
    for p in lp:
        c.point(p, color="ink", hollow=True, r=1.8)
    c.label(lp[0], r"\text{Latin}", pos="below right", size="footnotesize")
