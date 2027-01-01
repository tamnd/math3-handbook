"""A17, Chapter 7, fig:psdm-opening. The Loewner order as the inclusion of ellipses, and its failure for the squares.

Each positive semidefinite 2 x 2 matrix M is drawn as E(M) = {M^(1/2) u : |u| <= 1}. For A = [[1, 1], [1, 1]] and
B = [[2, 1], [1, 1]] the difference B - A = diag(1, 0) is positive semidefinite, so E(A) lies in E(B). The method:
the program computes the square roots with numpy.linalg.eigh, checks that A^(1/2) = A / sqrt 2 and (A^2)^(1/2) = A,
checks B - A >= 0 and that B^2 - A^2 has a negative eigenvalue. A point p lies in E(M) for invertible M exactly when
p^T M^(-1) p <= 1. The program checks that the segment E(A), from -(1, 1) to (1, 1), has p^T B^(-1) p <= 1 with
equality at the ends, and that the segment E(A^2), from -sqrt 2 (1, 1) to sqrt 2 (1, 1), leaves E(B^2) at the
points s(1, 1) with |s| = 1, where p^T B^(-2) p = s^2.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint
from mhb.figlib import FILL

A = np.array([[1.0, 1.0], [1.0, 1.0]])
B = np.array([[2.0, 1.0], [1.0, 1.0]])
A2, B2 = A @ A, B @ B


def root(M):
    w, V = np.linalg.eigh(M)
    assert np.all(w > -1e-12)
    return V @ np.diag(np.sqrt(np.clip(w, 0, None))) @ V.T


assert np.allclose(root(A), A / np.sqrt(2))
assert np.allclose(root(A2), A)
assert np.all(np.linalg.eigvalsh(B - A) >= -1e-12)
assert np.isclose(np.min(np.linalg.eigvalsh(B2 - A2)), 1.5 - np.sqrt(13) / 2)
T = np.linspace(0, 2 * np.pi, 241)
CIRC = np.stack([np.cos(T), np.sin(T)])
EB = (root(B) @ CIRC).T
EB2 = (root(B2) @ CIRC).T
one = np.array([1.0, 1.0])
Binv, B2inv = np.linalg.inv(B), np.linalg.inv(B2)
for s in np.linspace(-1, 1, 41):
    p = s * one
    assert p @ Binv @ p <= 1 + 1e-12
assert np.isclose(one @ Binv @ one, 1.0)
for s in np.linspace(-np.sqrt(2), np.sqrt(2), 41):
    p = s * one
    assert np.isclose(p @ B2inv @ p, s * s)
# the ends of the segments are the images of u = (1, 1)/sqrt 2
u = one / np.sqrt(2)
assert np.allclose(root(A) @ u, one) and np.allclose(A @ u, np.sqrt(2) * one)

ALT = ("Two panels. Left: a shaded tilted ellipse labeled E(B) and a thick colored segment E(A) through its center, "
       "along the diagonal; the ends of the segment touch the ellipse. Right: a larger and thinner shaded ellipse "
       "E(B squared) and a longer colored segment E(A squared) along the same diagonal; the segment crosses the "
       "ellipse at two marked points and sticks out at both ends.")

W, H = 2.55, 1.75


def panel(cv, ell, seg_end, lab_ell, lab_seg, cross):
    cv.view(-W, W, -H, H)
    cv.line((-W, 0), (W, 0))
    cv.line((0, -H), (0, H))
    cv.path(ell, closed=True, color=None, fill=tint("muted", 0.85), layer=FILL)
    cv.path(ell, closed=True, color="ink", width=style.VECTOR)
    cv.segment(-seg_end, seg_end, color="accent", width=2.0)
    for p in cross:
        cv.point(p, r=1.8)
    cv.label(-seg_end, lab_seg, pos="below", color="accent", size="footnotesize", halo=True)
    side = ell[np.argmax(ell[:, 0] - ell[:, 1])]
    cv.label(side, lab_ell, pos="below right", size="footnotesize")


@figure("a17-psdm-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    panel(a, EB, one, r"E(B)", r"E(A)", [])
    a.caption = r"$B - A = \operatorname{diag}(1, 0) \succeq 0$"
    panel(b, EB2, np.sqrt(2) * one, r"E(B^2)", r"E(A^2)", [one, -one])
    b.caption = r"$B^2 - A^2$ has the eigenvalue $\tfrac32 - \tfrac{\sqrt{13}}{2} < 0$"
