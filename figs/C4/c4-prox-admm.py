"""C4, Chapter 10, fig:prox-admm. The residuals of ADMM on a consensus least squares problem.

The problem is RandomConsensus(10, 5, 3, 2) of examples/C4/proximal: ten blocks, each a 5 x 3 matrix A_i and a vector
b_i with entries Uniform() of the generator SplitMix64 from the seed 2. The aim is to minimize the sum of
(1/2) ||A_i x_i - b_i||^2 subject to x_i = z for all i. ADMM in scaled form starts from z = u_i = 0. After step k the
primal residual is r_k = ||(x_i - z)_i|| over all blocks and the dual residual is s_k = rho sqrt(10) ||z_k - z_{k-1}||.
Both first fall below 10^-6 at the step 413 for rho = 0.1, 46 for rho = 1 and 109 for rho = 10, as in TestConsensus.
The program checks these counts, checks that z at the end solves the stacked least squares problem, and draws r_k
and s_k for rho = 1 in panel (a) and max(r_k, s_k) for the three values of rho in panel (b)."""

import math

import numpy as np

from mhb.figlib import FULL, figure

from _c4prox import consensus_admm, first_both, random_consensus

BLOCKS = random_consensus(10, 5, 3, 2)
RHOS = (0.1, 1.0, 10.0)
K = 450
RUNS = {rho: consensus_admm(BLOCKS, rho, K) for rho in RHOS}
COUNTS = {rho: first_both(RUNS[rho][1], RUNS[rho][2], 1e-6) for rho in RHOS}
assert COUNTS == {0.1: 413, 1.0: 46, 10.0: 109}
AS = np.vstack([A for A, _ in BLOCKS])
BS = np.concatenate([b for _, b in BLOCKS])
ZLS = np.linalg.lstsq(AS, BS, rcond=None)[0]
for rho in RHOS:
    assert np.linalg.norm(RUNS[rho][0] - ZLS) < 1e-6
Y0, Y1 = -8.0, 1.0


def series(v, n):
    """The points (k, log10 v_k) for k = 1, ..., n, where v[k - 1] is the residual after step k, up to the first
    value below 10^Y0."""
    out = []
    for k in range(1, n + 1):
        out.append((k, math.log10(max(v[k - 1], 10**Y0))))
        if v[k - 1] < 10**Y0:
            break
    return out


ALT = ("Two panels with values on a logarithmic scale from 10^-8 to 10. (a) For rho = 1, the primal residual r_k and "
       "the dual residual s_k against k from 1 to 60. Both fall along nearly straight lines, s below r, and both are "
       "below 10^-6 from k = 46. (b) The larger of the two residuals against k from 1 to 450 for rho = 0.1, 1 and 10. "
       "The line for rho = 1 falls fastest and reaches 10^-6 at k = 46, the line for rho = 10 at k = 109, and the "
       "line for rho = 0.1 falls slowest and reaches 10^-6 at k = 413.")

YT = dict(yticks=[-8, -6, -4, -2, 0], yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])


@figure("c4-prox-admm", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def admm(a, b):
    _, R, S = RUNS[1.0]
    a.view(-6, 68, Y0 - 1.1, Y1 + 0.6)
    a.axes(0, 60, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=3, xticks=[0, 20, 40, 60], **YT)
    a.segment((0, -6), (60, -6), color="muted", width=0.4, dash="dotted")
    a.curve(series(R, 60), color="series1", width=1.1)
    a.curve(series(S, 60), color="series2", width=1.1)
    a.point((46, -6), color="ink", r=1.5)
    a.label((22, math.log10(R[21])), "r_k", pos="above right", color="series1")
    a.label((14, math.log10(S[13])), "s_k", pos="below left", color="series2")
    a.caption = r"$r_k$ and $s_k$ for $\rho = 1$"
    b.view(-45, 500, Y0 - 1.1, Y1 + 0.6)
    b.axes(0, 450, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=22, xticks=[0, 100, 200, 300, 400],
           **YT)
    b.segment((0, -6), (450, -6), color="muted", width=0.4, dash="dotted")
    for rho, col in zip(RHOS, ("series1", "series2", "series3")):
        _, R, S = RUNS[rho]
        b.curve(series([max(r, s) for r, s in zip(R, S)], K), color=col, width=1.1)
        b.point((COUNTS[rho], -6), color=col, r=1.5)
    b.label((300, math.log10(max(RUNS[0.1][1][299], RUNS[0.1][2][299]))), r"\rho = 0.1", pos="above right",
            color="series1")
    b.label((28, -7.2), r"\rho = 1", pos="left", color="series2")
    b.label((120, -4.2), r"\rho = 10", pos="right", color="series3")
    b.caption = r"$\max(r_k, s_k)$ for three values of $\rho$"
