"""N10, Chapter 6, fig:rotn-subadditive. The displacements F^n(x) - x of the lift F of eq:rotn-arnold with
omega = 0.3 and K = 0.8.

Panel (a) shows F^n(x) - x for x = 0, 1/3, 2/3 and n <= 30 in the band |y - n rho| < 1. Panel (b) shows the largest
and the least displacement over a grid of 2000 points of [0, 1), divided by n, for n <= 60. The program computes
rho = 0.2813 from an orbit of 10^6 steps (error below 10^-6), checks that all the drawn displacements lie in the
band, that m_n <= n rho <= M_n and M_n - m_n < 1 for every n, as in the proof of thm:rotn-rotation-number.
"""

import numpy as np
from n10rotn import arnold, rotation_number

from mhb.figlib import FULL, figure, style

F = arnold(0.3, 0.8)
RHO = rotation_number(F, 10**6)
assert abs(RHO - 0.2813) < 5e-5, RHO
X0 = [0.0, 1 / 3, 2 / 3]
N1, N2 = 30, 60
DISP = []
for x in X0:
    y, row = x, [0.0]
    for _ in range(N1):
        y = F(y)
        row.append(y - x)
    DISP.append(row)
assert all(abs(d - n * RHO) < 1 for row in DISP for n, d in enumerate(row))
G = np.arange(2000) / 2000
Y = G.copy()
MX, MN = [], []
for n in range(1, N2 + 1):
    Y = F(Y)
    M, m = float((Y - G).max()), float((Y - G).min())
    assert m <= n * RHO + 1e-9 and n * RHO <= M + 1e-9 and M - m < 1, n
    MX.append(M / n)
    MN.append(m / n)
assert MX[-1] - MN[-1] < 1 / N2

ALT = ("Two panels. Left: a shaded band around the line y = 0.28 n for n from 0 to 30, and inside it three rising "
       "staircase-like broken lines, the displacements of three points. Right: two sequences of dots against n "
       "from 1 to 60, one above and one below a dashed horizontal line at 0.28; both close in on the line.")


@figure("n10-rotn-subadditive", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def subadditive(a, b):
    a.view(-2, N1 + 3, -1.3, N1 * RHO + 1.8)
    band = [(n, max(n * RHO - 1, 0)) for n in range(N1 + 1)] + [(n, n * RHO + 1) for n in range(N1, -1, -1)]
    a.region(band, color="muted", k=0.9)
    a.axes(0, N1, 0, 9, xlabel="n", ylabel="", xticks=[10, 20, 30], yticks=[4, 8], over=1)
    for i, row in enumerate(DISP):
        a.path(list(enumerate(row)), color=f"series{i + 1}", width=style.VECTOR)
    a.caption = "$F^n(x) - x$"
    b.view(-4, N2 + 6, 0.12, 0.45)
    b.axes(0, N2, 0.15, 0.4, xlabel="n", ylabel="", xticks=[20, 40, 60], yticks=[0.2, 0.3, 0.4],
           origin=(0, 0.15), zero="", over=0.02)
    b.path([(0, RHO), (N2, RHO)], color="muted", width=style.CTRL, dash="dashed")
    for n in range(1, N2 + 1):
        if 0.15 <= MX[n - 1] <= 0.42:
            b.point((n, MX[n - 1]), color="series1", r=1.0)
        if 0.15 <= MN[n - 1] <= 0.42:
            b.point((n, MN[n - 1]), color="series2", r=1.0)
    b.label((N2, RHO), "\\rho", pos="right")
    b.caption = "$M_n/n$ and $m_n/n$"
