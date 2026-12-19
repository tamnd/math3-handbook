"""C3, Chapter 6, fig:ept-bauer-fike. The matrix A with rows (1, 1, 0), (0, 2, 1), (0, 0, 3) has the eigenvalues
1, 2, 3 and the eigenvector matrix V with unit columns, kappa_2(V) = 3.78. For 200 complex matrices E, read from the
stream lcg(3600, 3) nine real parts and nine imaginary parts at a time, scaled to ||E||_2 = 0.1, the
eigenvalues of A + E lie in the Bauer-Fike discs of radius kappa_2(V) * 0.1 = 0.378 about 1, 2, 3. The program
checks this, and that they reach at most 0.17 from an eigenvalue, less than half the radius. For E_0 = the first
of them, the Gershgorin discs of V^{-1}(A + E_0)V are disjoint and each holds exactly one eigenvalue of A + E_0;
their radii are below 0.21."""

import numpy as np

from _arn import lcg
from mhb.figlib import WIDE, figure

A = np.array([[1.0, 1, 0], [0, 2, 1], [0, 0, 3]])
LAM, V = np.linalg.eig(A)
order = np.argsort(LAM.real)
LAM, V = LAM[order].real, V[:, order]
KV = np.linalg.cond(V)
assert abs(KV - 3.78) < 0.005
R = KV * 0.1
ES = []
STREAM = lcg(18 * 200, 3).reshape(200, 2, 3, 3)
for re, im in STREAM:
    E = re + 1j * im
    ES.append(E * 0.1 / np.linalg.norm(E, 2))
MU = np.concatenate([np.linalg.eigvals(A + E) for E in ES])
DIST = np.array([np.min(np.abs(m - LAM)) for m in MU])
assert DIST.max() <= R and 0.16 < DIST.max() < 0.17
F = np.linalg.solve(V, (A + ES[0]) @ V)
CEN = np.diag(F)
RAD = np.sum(np.abs(F), axis=1) - np.abs(CEN)
assert RAD.max() < 0.21
MU0 = np.linalg.eigvals(A + ES[0])
for i in range(3):
    inside = [m for m in MU0 if abs(m - CEN[i]) <= RAD[i]]
    assert len(inside) == 1
    for j in range(i + 1, 3):
        assert abs(CEN[i] - CEN[j]) > RAD[i] + RAD[j]

ALT = ("The complex plane from 0.5 to 3.5. About each eigenvalue 1, 2 and 3 of A (black dots) is a dashed grey "
       "circle of radius 0.378, the Bauer-Fike disc. Grey dots, the eigenvalues of 200 perturbed matrices, fill "
       "smaller blobs inside the circles. Three solid accent circles, the Gershgorin discs for one perturbation, "
       "each hold one accent dot, an eigenvalue of that perturbed matrix.")


@figure("c3-ept-bauer-fike", size=(WIDE, 2.0), alt=ALT)
def bauer_fike(c):
    c.axes(0.5, 3.5, -0.45, 0.45, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2, 3],
           yticks=[], origin=(0.5, -0.45), zero="", grid=False, over=0.15)
    for lam in LAM:
        c.circle((lam, 0), R, color="muted", width=0.6, dash="dashed")
    for z in MU:
        c.point((z.real, z.imag), r=0.45, color="muted")
    for i in range(3):
        c.circle((CEN[i].real, CEN[i].imag), RAD[i], color="accent", width=0.7)
    for z in MU0:
        c.point((z.real, z.imag), r=1.0, color="accent")
    for lam in LAM:
        c.point((lam, 0), r=1.1, color="ink")
