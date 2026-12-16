"""P2, Chapter 12, fig:nlm-gls (04-nlm-gls.md). Ordinary and weighted least squares when the spread grows with x.

The method: numpy seed 7. The loads are x_i = 0.25 i for i = 1, ..., 40, and Y_i = 2 + 0.5 x_i + e_i with e_i normal
of sd 0.25 x_i. The first draw is the data of panel (a); then 2000 more data sets give the slopes of panel (b), as
density histograms with the bin width 0.02. The weights are x_i^(-2). The program checks that both slopes have the
mean 0.5 to within 0.01, and that their standard deviations are within 10 percent of the exact values
sqrt(sum (x - xbar)^2 sd_i^2) / S_xx and sqrt([(X^T W X)^(-1)]_11).
"""

import math

import numpy as np
from nlmkit import steps

from mhb.figlib import FULL, figure, style

X = 0.25 * np.arange(1, 41)
SD = 0.25 * X
D = np.column_stack([np.ones(40), X])
W = 1 / X ** 2
GO = np.linalg.inv(D.T @ D) @ D.T
GW = np.linalg.inv(D.T @ (W[:, None] * D)) @ (D.T * W)
RNG = np.random.default_rng(7)
Y = 2 + 0.5 * X + RNG.normal(0, SD)
BO, BW = GO @ Y, GW @ Y
SIMS = 2 + 0.5 * X[None, :] + RNG.normal(0, 1, (2000, 40)) * SD[None, :]
SO, SW = SIMS @ GO[1], SIMS @ GW[1]
XB, SXX = X.mean(), ((X - X.mean()) ** 2).sum()
EXO = math.sqrt((((X - XB) ** 2) * SD ** 2).sum()) / SXX
EXW = math.sqrt(np.linalg.inv(D.T @ (W[:, None] * D))[1, 1] * 0.0625)
assert abs(SO.mean() - 0.5) < 0.01 and abs(SW.mean() - 0.5) < 0.01
assert abs(SO.std() / EXO - 1) < 0.1 and abs(SW.std() / EXW - 1) < 0.1 and EXW < EXO
ALT = ("Panel a: forty points whose spread grows from left to right, with the true line, the ordinary least squares "
       "line and the weighted least squares line, all close together. Panel b: two histograms of slopes centred at "
       "0.5; the weighted one is taller and narrower.")


@figure("p2-nlm-gls", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def gls(a, b):
    a.axes(0, 10.5, 0, 12, xlabel="x", ylabel="y", xticks=[2, 4, 6, 8, 10], yticks=[2, 4, 6, 8, 10],
           origin=(0, 0), zero="", over=0.4)
    for x, y in zip(X, Y):
        a.point((x, y), color="ink", r=1.1)
    a.segment((0, 2), (10.3, 2 + 0.5 * 10.3), color="muted", width=style.CTRL, dash="dotted")
    a.segment((0, BO[0]), (10.3, BO[0] + BO[1] * 10.3), color="series1", width=style.VECTOR)
    a.segment((0, BW[0]), (10.3, BW[0] + BW[1] * 10.3), color="series2", width=style.VECTOR, dash="dashed")
    a.caption = "the data and three lines"
    edges = np.arange(0.2, 0.8001, 0.02)
    ymax = 0
    for s, col, dash in ((SO, "series1", "solid"), (SW, "series2", "dashed")):
        h, _ = np.histogram(s, bins=edges)
        h = h / (len(s) * 0.02)
        ymax = max(ymax, h.max())
        b.path(steps(edges, h), color=col, width=style.VECTOR, dash=dash)
    b.axes(0.2, 0.8, 0, 10, xlabel=r"\text{slope}", ylabel="", xticks=[0.3, 0.5, 0.7], yticks=[5, 10],
           origin=(0.2, 0), zero="", over=0.03)
    b.label((0.62, 8.5), r"\text{weighted}", pos="right", size="footnotesize", color="series2")
    b.label((0.62, 7.2), r"\text{ordinary}", pos="right", size="footnotesize", color="series1")
    b.caption = "the two slopes, 2000 data sets"
    assert ymax < 10
