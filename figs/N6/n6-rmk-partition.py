"""N6, Chapter 12, fig:rmk-partition. A partition of unity on the compact set K = [0, 3] by three bumps.

The open sets are U_1 = (-0.5, 1.3), U_2 = (0.7, 2.3) and U_3 = (1.7, 3.5), and they cover K. Let g_i be 1 on F_i and
0 outside F_i + (-0.25, 0.25), linear between, with F_1 = [0, 1], F_2 = [1, 2] and F_3 = [2, 3]. Then h_1 = g_1, h_2
= (1 - g_1) g_2 and h_3 = (1 - g_1)(1 - g_2) g_3, and h_1 + h_2 + h_3 = 1 - (1 - g_1)(1 - g_2)(1 - g_3). The figure
draws h_1, h_2, h_3 in three colours, their sum dashed, and the sets U_i as bars above the graph.

The program checks that each h_i lies in [0, 1], that its support lies in U_i, and that the sum is 1 on K and lies in
[0, 1] everywhere.
"""

import numpy as np

from mhb.figlib import FULL, figure

U = [(-0.5, 1.3), (0.7, 2.3), (1.7, 3.5)]
F = [(0.0, 1.0), (1.0, 2.0), (2.0, 3.0)]
R = 0.25


def g(i, x):
    a, b = F[i]
    return np.clip(np.minimum((x - a) / R + 1, (b - x) / R + 1), 0, 1)


XS = np.linspace(-0.8, 3.8, 1841)
G = [g(i, XS) for i in range(3)]
H = [G[0], (1 - G[0]) * G[1], (1 - G[0]) * (1 - G[1]) * G[2]]
S = H[0] + H[1] + H[2]
for i in range(3):
    assert H[i].min() >= 0 and H[i].max() <= 1
    nz = XS[H[i] > 0]
    assert U[i][0] < nz.min() and nz.max() < U[i][1]
on_k = (XS >= 0) & (XS <= 3)
assert np.allclose(S[on_k], 1, atol=1e-15) and S.min() >= 0 and S.max() <= 1 + 1e-15

ALT = ("Three bump functions on the line, in three colours, under three bars that mark the open sets U_1, U_2 and "
       "U_3. Each bump is zero outside its bar. A dashed line shows their sum: it equals 1 on the interval from 0 "
       "to 3 and falls to 0 outside.")


@figure("n6-rmk-partition", size=(FULL, 1.7), aspect="auto", alt=ALT)
def partition(a):
    a.axes(-0.8, 3.8, 0, 1.55, xlabel="x", ylabel="", xticks=[0, 1, 2, 3], yticks=[1], over=0.15, origin=(-0.8, 0))
    for i, (lo, hi) in enumerate(U):
        y = 1.2 + 0.12 * i
        a.segment((lo, y), (hi, y), color=f"series{i + 1}", width=1.4)
        a.label((hi, y), f"U_{i + 1}", pos="right", size="footnotesize")
    for i in range(3):
        a.path(list(zip(XS, H[i])), color=f"series{i + 1}", width=1.0)
    a.path(list(zip(XS, S)), color="ink", width=0.7, dash="dashed")
    a.label((0.45, H[0][np.searchsorted(XS, 0.45)]), "h_1", pos="below", size="footnotesize")
    a.label((1.5, 0.95), "h_2", pos="below", size="footnotesize")
    a.label((2.5, 0.95), "h_3", pos="below", size="footnotesize")
