"""C5, Chapter 9, fig:spc-perturbation. The three simulated groups of fig:spc-spectrum with the Gaussian graph,
sigma = 0.7, split into the weights W_0 inside the groups and W_1 between them. For W_0 + t W_1, t from 0 to
1 in steps of 0.05, the sine of the largest canonical angle between the indicator vectors of the groups and the three least
eigenvectors of L, and the bound |E| / delta of Davis and Kahan, on a logarithmic scale. The program checks the
numbers of Section 9.6: lambda_4(L_0) = 1.7174, d_out = 4.3203, the sine 0.0181 and bound 0.1399 at t = 0.05, the
bound passing 1 between t = 0.3 and 0.35, the sine 0.1572, |E| = 4.7626 and delta = 1.5488 at t = 1, and the ratio
of bound to sine between 7.7 and 19.6."""

import math

import numpy as np

from _spc import gaussian, laplacian, smallest, three_blobs
from mhb.figlib import FULL, figure

X, G = three_blobs()
W = gaussian(X, 0.7)
SAME = G[:, None] == G[None, :]
L0, LB = laplacian(np.where(SAME, W, 0)), laplacian(np.where(SAME, 0, W))
EV0 = smallest(L0)[0]
NB = smallest(LB)[0][-1]
Z = np.stack([(G == j) / math.sqrt((G == j).sum()) for j in range(3)], axis=1)
TS = [i / 20 for i in range(21)]
SIN, BOUND, NORME, DELTA = [], [], [], []
for t in TS:
    ev, U = smallest(L0 + t * LB)
    cos = np.linalg.svd(Z.T @ U[:, :3], compute_uv=False)
    SIN.append(math.sqrt(max(0.0, 1 - cos.min() ** 2)))
    NORME.append(t * NB)
    DELTA.append(EV0[3] - ev[2])
    BOUND.append(NORME[-1] / DELTA[-1])
DOUT = np.where(SAME, 0, W).sum(1).max()
assert round(EV0[3], 4) == 1.7174 and round(DOUT, 4) == 4.3203 and round(2 * DOUT, 4) == 8.6406
assert [round(SIN[1], 4), round(BOUND[1], 4)] == [0.0181, 0.1399]
assert BOUND[6] < 1 < BOUND[7]
assert [round(SIN[20], 4), round(NORME[20], 4), round(DELTA[20], 4)] == [0.1572, 4.7626, 1.5488]
RATIO = [b / s for b, s in zip(BOUND[1:], SIN[1:])]
assert [round(min(RATIO), 1), round(max(RATIO), 1)] == [7.7, 19.6]
assert all(s < b for s, b in zip(SIN[1:], BOUND[1:])) and max(BOUND) < 10 and min(SIN[1:]) > 0.01

ALT = ("A plot against t from 0 to 1 on a logarithmic vertical scale from 0.01 to 10. The solid accent curve, the "
       "sine of the angle, rises from about 0.02 to about 0.16. The dashed curve, the bound, rises from about 0.14 "
       "to about 3, always well above the sine, and crosses the horizontal line at 1 between t = 0.3 and 0.35.")


def y(v):
    return math.log10(v)


@figure("c5-spc-perturbation", size=(FULL, 2.2), aspect="auto", alt=ALT)
def perturbation(c):
    c.axes(0, 1.05, -2, 1, xlabel="t", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[-2, -1, 0, 1],
           yticklabels=["0.01", "0.1", "1", "10"], origin=(0, -2), zero="", over=0.05)
    c.segment((0, 0), (1.05, 0), color="muted", width=0.4, dash="dotted")
    c.curve([(t, y(s)) for t, s in zip(TS[1:], SIN[1:])], color="accent")
    c.path([(t, y(b)) for t, b in zip(TS[1:], BOUND[1:])], color="ink", width=0.8, dash="dashed")
    c.label((1, y(SIN[20])), r"\sin \theta_{\max}", pos="right", size="scriptsize", gap=3)
    c.label((1, y(BOUND[20])), r"\lVert E \rVert / \delta", pos="right", size="scriptsize", gap=3)
