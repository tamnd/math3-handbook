"""C3, Chapter 9, fig:cit-young-map. The eigenvalues of the SOR matrix of the 5-point matrix of the 7 by 7 grid in
the complex plane, for omega = 1.2 below the best value 1.446 and omega = 1.7 above it.

The program computes the 49 eigenvalues with numpy and checks that each one is a root of Young's relation
(lambda + omega - 1)^2 = lambda omega^2 mu^2 for an eigenvalue mu of the Jacobi matrix. For omega = 1.2 there are
13 real eigenvalues and rho = 0.778; for omega = 1.7 all 49 lie on the circle of radius 0.7."""

import math

import numpy as np

from _cit import jacobi_eigs, optimal_omega, sor_matrix, young_roots
from mhb.figlib import WIDE, figure

M = 7
MU = jacobi_eigs(M)
W0 = optimal_omega(math.cos(math.pi / 8))
assert round(W0, 3) == 1.446
DATA = {}
for w in (1.2, 1.7):
    ev = np.linalg.eigvals(sor_matrix(M, w))
    roots = [r for mu in MU for r in young_roots(mu, w)]
    assert all(min(abs(e - r) for r in roots) < 1e-6 for e in ev)
    DATA[w] = ev
assert sum(abs(e.imag) < 1e-9 for e in DATA[1.2]) == 13 and round(max(abs(DATA[1.2])), 3) == 0.778
assert all(abs(abs(e) - 0.7) < 1e-6 for e in DATA[1.7])

ALT = ("Two pictures of the complex plane with the unit circle. Left, omega = 1.2: most eigenvalues lie on a "
       "dashed circle of radius 0.2, and 13 lie on the real axis, the largest at 0.778. Right, omega = 1.7: all 49 "
       "eigenvalues lie on the dashed circle of radius 0.7.")


@figure("c3-cit-young-map", size=(WIDE, 2.2), panels=2, alt=ALT)
def young_map(*cs):
    for c, w in zip(cs, (1.2, 1.7)):
        c.segment((-1.15, 0), (1.15, 0), color="muted", width=0.4)
        c.segment((0, -1.15), (0, 1.15), color="muted", width=0.4)
        c.circle((0, 0), 1.0, color="muted", width=0.5)
        c.circle((0, 0), w - 1, color="accent", width=0.6, dash="dashed")
        for e in DATA[w]:
            c.point((e.real, e.imag), r=1.5, color="ink")
        c.label((1.0, 0), "1", pos="below right", size="footnotesize", color="muted", gap=2)
        c.caption = rf"$\omega = {w}$"
