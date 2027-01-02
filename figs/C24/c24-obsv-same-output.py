"""C24, Chapter 3, fig:obsv-same-output. Two motions of the satellite with the same radius.

The state is (r, r', s, s') with r'' = 3r + 2s' and s'' = -2r' (unit of time 1/omega). The starts (0.1, 0, 0, -0.2)
and (0.1, 0, 0.3, -0.2) give r = 0.1 cos t, and s = -0.2 sin t and s = 0.3 - 0.2 sin t. The program solves the system
by the matrix exponential (a Taylor series with scaling and squaring) and checks the closed forms at each sample.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[0.0, 1, 0, 0], [3, 0, 0, 2], [0, 0, 0, 1], [0, -2, 0, 0]])
X1 = np.array([0.1, 0.0, 0.0, -0.2])
X2 = np.array([0.1, 0.0, 0.3, -0.2])
TEND, T1 = 4 * math.pi, 1.0


def expm(m):
    k = max(0, int(math.ceil(math.log2(max(np.abs(m).sum(axis=1).max(), 1e-12)))) + 4)
    s = m / 2 ** k
    out, term = np.eye(len(m)), np.eye(len(m))
    for j in range(1, 30):
        term = term @ s / j
        out = out + term
    for _ in range(k):
        out = out @ out
    return out


TS = np.linspace(0.0, TEND, 241)
TRAJ1 = np.array([expm(A * t) @ X1 for t in TS])
TRAJ2 = np.array([expm(A * t) @ X2 for t in TS])
for t, x1, x2 in zip(TS, TRAJ1, TRAJ2):
    assert abs(x1[0] - 0.1 * math.cos(t)) < 1e-9 and abs(x2[0] - x1[0]) < 1e-9
    assert abs(x1[2] + 0.2 * math.sin(t)) < 1e-9 and abs(x2[2] - 0.3 + 0.2 * math.sin(t)) < 1e-9
D1, D2 = expm(A * T1) @ X1, expm(A * T1) @ X2
assert abs(D1[0] - D2[0]) < 1e-12

ALT = ("Two panels. The left panel has the angle error s on the horizontal axis and the radius error r on the "
       "vertical axis. It shows two equal ellipses, one about s = 0 and one about s = 0.3. A dot on each ellipse marks "
       "the time t = 1; the two dots are at the same height, joined by a dashed horizontal line. The right panel shows "
       "the common output r(t) = 0.1 cos t for t from 0 to 4 pi, a cosine wave that makes two full turns.")


@figure("c24-obsv-same-output", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def same_output(left, right):
    left.view(-0.32, 0.62, -0.17, 0.17)
    left.axes(-0.25, 0.55, -0.13, 0.13, xlabel="s", ylabel="r", xticks=[0, 0.3], xticklabels=["0", "0.3"],
              yticks=(), over=0.03)
    left.curve(TRAJ1[:, [2, 0]], color="ink", width=0.8)
    left.curve(TRAJ2[:, [2, 0]], color="accent")
    left.helper((D1[2], D1[0]), (D2[2], D2[0]))
    left.point((D1[2], D1[0]), color="ink")
    left.point((D2[2], D2[0]), color="accent")
    right.view(-0.8, 15.0, -0.17, 0.17)
    right.axes(0, 14.2, -0.13, 0.13, xlabel="t", ylabel="r", xticks=[math.pi, 2 * math.pi, 3 * math.pi, TEND],
               xticklabels=[r"\pi", r"2\pi", r"3\pi", r"4\pi"], yticks=[0.1, -0.1], yticklabels=["0.1", "-0.1"],
               over=0.03)
    right.curve(np.column_stack([TS, TRAJ1[:, 0]]), color="accent")
