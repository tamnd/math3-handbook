"""A1, Chapter 13, fig:pseudoinverse-geometry. What the pseudoinverse does when A x = b has no solution.

A = [[1, 2], [2, 4]] has rank 1: its row space and column space are the line through (1, 2), its null space the line
through (-2, 1). Right panel (R^m): b = (3, 1) is not in C(A); its projection is p = (1, 2), and b - p is
perpendicular to C(A). Left panel (R^n): the solutions of A x = p fill the line x1 + 2 x2 = 1, parallel to N(A). The
pseudoinverse picks the shortest one, x+ = A+ b = (1/5, 2/5), where that line meets the row space at a right angle.
The method: the program computes A+ = V Sigma+ U^T from svd_checked, checks A+ = A / 25, A x+ = p, and that x+ is in
the row space.
"""

import numpy as np
from c13kit import axes2, svd_checked

from mhb.figlib import FULL, figure, style

A = np.array([[1.0, 2.0], [2.0, 4.0]])
S, U, V = svd_checked(A)
assert np.isclose(S[0], 5) and S[1] < 1e-12
PINV = S[0] ** -1 * np.outer(V[:, 0], U[:, 0])
assert np.allclose(PINV, A / 25) and np.allclose(PINV, np.linalg.pinv(A))
B = np.array([3.0, 1.0])
P = A @ PINV @ B
XP = PINV @ B
assert np.allclose(P, (1, 2)) and np.allclose(XP, (0.2, 0.4)) and np.allclose(A @ XP, P)
D, N = np.array([1.0, 2.0]) / np.sqrt(5), np.array([-2.0, 1.0]) / np.sqrt(5)
X2 = XP + 0.9 * N
assert np.allclose(A @ X2, P) and np.linalg.norm(X2) > np.linalg.norm(XP)
ALT = ("Left: the row space and the null space of A as two perpendicular lines, the line of solutions of A x = p "
       "parallel to the null space, and x+ at the foot of the perpendicular from 0. Right: the column space line, "
       "the point b off the line, and its projection p.")


@figure("a1-pseudoinverse-geometry", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def pinv(a, b):
    a.view(-1.6, 1.6, -1.2, 1.6)
    axes2(a, 1.2)
    a.line(-1.4 * D, 1.6 * D, color="accent")
    a.line(-1.3 * N, 1.4 * N, color="muted")
    a.line(XP - 1.3 * N, XP + 1.4 * N, color="ink")
    a.label(1.5 * D, r"C(A^{\mathsf T})", pos="right", size="footnotesize", color="accent", halo=True)
    a.label(-1.3 * N, "N(A)", pos="below", size="footnotesize", halo=True)
    a.label(XP + 1.4 * N, r"A\mathbf{x} = \mathbf{p}", pos="left", size="footnotesize", halo=True)
    a.right_angle(XP, XP + D, XP + N)
    a.arrow((0, 0), XP, color="accent")
    a.label(XP, r"\mathbf{x}^{+}", pos="right", color="accent", gap=6.0, halo=True)  # clear of the line C(A^T)
    a.point(X2, r"\mathbf{x}", pos="above right", halo=True)
    a.helper((0, 0), X2)
    a.caption = r"in $\mathbb{R}^n$: the shortest solution"
    b.view(-0.6, 3.6, -0.6, 3.2)
    axes2(b, 0.5)
    b.line(-0.25 * D, 3.3 * D, color="accent")
    b.label(3.3 * D, "C(A)", pos="right", size="footnotesize", color="accent", halo=True)
    b.point(B, r"\mathbf{b}", pos="right", halo=True)
    b.point(P, r"\mathbf{p} = A\mathbf{x}^{+}", pos="left", color="accent", halo=True)
    b.helper(P, B)
    b.right_angle(P, P + D, B)
    b.caption = r"in $\mathbb{R}^m$: the projection of $\mathbf{b}$"
