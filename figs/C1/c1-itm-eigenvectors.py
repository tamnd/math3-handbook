"""C1, Chapter 8, fig:itm-eigenvectors. Three eigenvectors of the one-dimensional discrete Laplacian.

For m = 7 interior points (h = 1/8) the vectors v_k with entries sin(k pi x_j), x_j = jh, are eigenvectors of the
matrix (1/h^2) tridiag(-1, 2, -1) with the eigenvalues (4/h^2) sin^2(k pi h/2). The program checks this for
k = 1, 2, 7 with numpy, and that the eigenvalues of numpy.linalg.eigvalsh agree with the formula for all k. It
draws the grid values as points on the curve sin(k pi x)."""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 7
H = 1 / (M + 1)
A = (2 * np.eye(M) - np.eye(M, k=1) - np.eye(M, k=-1)) / H ** 2
LAM = [4 / H ** 2 * math.sin(k * math.pi * H / 2) ** 2 for k in range(1, M + 1)]
assert np.allclose(sorted(np.linalg.eigvalsh(A)), LAM)
XS = [j * H for j in range(1, M + 1)]
for k in (1, 2, 7):
    v = np.array([math.sin(k * math.pi * x) for x in XS])
    assert np.allclose(A @ v, LAM[k - 1] * v)

ALT = ("Three panels, each with the interval from 0 to 1 and seven grid points inside. Panel (a) shows one hump "
       "of a sine curve through the grid values, for k = 1. Panel (b) shows a full sine wave, for k = 2. Panel (c) "
       "shows the fast wave sin(7 pi x); its values at the grid points alternate in sign, so the points zigzag.")


@figure("c1-itm-eigenvectors", size=(FULL, 1.5), panels=3, aspect="auto", alt=ALT)
def eigenvectors(*cs):
    for c, k in zip(cs, (1, 2, 7)):
        c.segment((0, 0), (1, 0), color="muted", width=0.5)
        c.function(lambda x, k=k: math.sin(k * math.pi * x), 0, 1, n=200, color="light", width=0.8)
        for x in XS:
            y = math.sin(k * math.pi * x)
            c.segment((x, 0), (x, y), color="muted", width=0.4)
            c.point((x, y), r=1.8, color="accent")
        c.point((0, 0), r=1.5, color="ink", hollow=True)
        c.point((1, 0), r=1.5, color="ink", hollow=True)
        c.segment((0, -1.05), (0, 1.05), color="light", width=0.3)
        c.caption = f"$k = {k}$, $\\lambda_{k} h^{{2}} = {LAM[k - 1] * H * H:.3f}$"
