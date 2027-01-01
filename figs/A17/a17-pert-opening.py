"""A17, Chapter 6, fig:pert-opening. A tiny change of a matrix moves its eigenvalues far, unless the matrix is symmetric.

Panel (a): N is the 10 x 10 matrix with ones directly above the diagonal, and E = e_10 e_1^T. The characteristic
polynomial of N + eps E is t^10 - eps, so for eps = 1e-10 the ten eigenvalues lie on the circle of radius 0.1. Panel (b):
S = N + N^T has the eigenvalues 2 cos(k pi / 11), and F = eps (e_1 e_10^T + e_10 e_1^T) has the norm eps. The method:
the program computes the eigenvalues with numpy, checks their moduli against 0.1, checks the formula 2 cos(k pi / 11),
and checks the Weyl bound max |lambda_k(S + F) - lambda_k(S)| <= eps for the sorted lists.
"""

import numpy as np

from mhb.figlib import FULL, figure

n, eps = 10, 1e-10
N = np.diag(np.ones(n - 1), 1)
E = np.zeros((n, n))
E[n - 1, 0] = 1.0
assert np.allclose(np.poly(N + eps * E), [1] + [0] * (n - 1) + [-eps], atol=1e-14)
ROOTS = np.roots([1] + [0] * (n - 1) + [-eps])
assert np.allclose(np.abs(ROOTS), 0.1, rtol=1e-9)
assert np.allclose(np.sort(np.angle(ROOTS) % (2 * np.pi)), 2 * np.pi * np.arange(n) / n, atol=1e-9)

S = N + N.T
F = eps * (np.outer(np.eye(n)[0], np.eye(n)[n - 1]) + np.outer(np.eye(n)[n - 1], np.eye(n)[0]))
assert np.isclose(np.linalg.norm(F, 2), eps, rtol=1e-12)
LS = np.linalg.eigvalsh(S)
LSF = np.linalg.eigvalsh(S + F)
assert np.allclose(LS, np.sort(2 * np.cos(np.arange(1, n + 1) * np.pi / (n + 1))), atol=1e-13)
assert np.max(np.abs(LSF - LS)) <= eps + 1e-13

ALT = ("Two panels. Left: a black dot at the origin and ten colored dots evenly spaced on a dashed circle of "
       "radius 0.1 around it. Right: a number line from minus 2 to 2 with ten black dots, symmetric about 0, "
       "closer together near the ends of the interval. Each black dot sits inside a colored ring at the same place.")


@figure("a17-pert-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 2), alt=ALT)
def opening(a, b):
    R = 0.16
    a.view(-R, R, -R, R)
    a.line((-R, 0), (R, 0))
    a.line((0, -R), (0, R))
    a.circle((0, 0), 0.1, color="muted", dash="dashed")
    a.scatter([(z.real, z.imag) for z in ROOTS], color="series1", r=2.0)
    a.point((0, 0), r=2.0)
    a.label((0.1 * np.cos(0.3), -0.1 * np.sin(0.3)), r"0.1", pos="below right", size="footnotesize")
    a.caption = r"$N + 10^{-10}E$: $\lambda^{10} = 10^{-10}$"
    b.view(-2.4, 2.4, -1.2, 1.2)
    b.number_line(-2, 2, step=1, halo=True)
    for x in LSF:
        b.point((x, 0), color="series1", hollow=True, r=3.2)
    for x in LS:
        b.point((x, 0), r=1.4)
    b.caption = r"$S$ and $S + F$ with $\lVert F \rVert = 10^{-10}$"
