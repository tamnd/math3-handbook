"""N12, Chapter 3, fig:spbd-riesz. The spectral measure of e_1 for the 4 x 4 Dirichlet matrix.

A = tridiag(-1, 2, -1) of size 4. The program computes its eigenvalues and orthonormal eigenvectors with numpy and the
weights |<v_k, e_1>|^2, and checks them against the formulas 2 - 2 cos(k pi/5) and (2/5) sin^2(k pi/5), the rounded
values 0.38, 1.38, 2.62, 3.62 and 0.138, 0.362 of the caption, the total mass 1, and the moments <e_1, A^j e_1> for
j <= 3. The atoms are drawn as stems of height equal to their mass.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N = 4
A = 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
LAM, V = np.linalg.eigh(A)
W = V[0, :] ** 2
K = np.arange(1, N + 1)
assert np.allclose(LAM, 2 - 2 * np.cos(K * math.pi / 5), atol=1e-13)
assert np.allclose(W, 0.4 * np.sin(K * math.pi / 5) ** 2, atol=1e-13)
assert np.allclose(np.round(LAM, 2), [0.38, 1.38, 2.62, 3.62])
assert np.allclose(np.round(W, 3), [0.138, 0.362, 0.362, 0.138])
assert abs(W.sum() - 1) < 1e-13
for j in range(4):
    assert abs((W * LAM ** j).sum() - np.linalg.matrix_power(A, j)[0, 0]) < 1e-12

ALT = ("Four vertical stems on the axis from 0 to 4, at 0.38, 1.38, 2.62 and 3.62, with heights 0.138, 0.362, 0.362 "
       "and 0.138: the two middle atoms are tall and the outer two are short, symmetric about 2.")


@figure("n12-spbd-riesz", size=(WIDE, 1.7), aspect="auto", alt=ALT)
def riesz(c):
    c.axes(0, 4.1, 0, 0.42, xlabel=r"\lambda", ylabel=r"\mu_{e_1}", xticks=[1, 2, 3, 4], yticks=[0.138, 0.362],
           yticklabels=["0.138", "0.362"])
    for y in (0.138, 0.362):
        c.path([(0, y), (4.1, y)], color="light", width=0.4, layer=0)
    for lam, w in zip(LAM, W):
        c.path([(lam, 0), (lam, w)], color="accent", width=1.2)
        c.point((lam, w), color="accent", r=2.0)
