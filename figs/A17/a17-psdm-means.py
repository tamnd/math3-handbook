"""A17, Chapter 7, fig:psdm-means. The ellipses of two matrices and of their harmonic, geometric and arithmetic means.

A = diag(1, 4) and B = [[5, 4], [4, 5]]. Each positive definite M is drawn as E(M) = {M^(1/2) u : |u| <= 1}, and
M <= N in the Loewner order exactly when E(M) lies in E(N). The method: the program computes H = 2 (A : B) with
A : B = (A^(-1) + B^(-1))^(-1), the geometric mean G = A^(1/2) (A^(-1/2) B A^(-1/2))^(1/2) A^(1/2) and
K = (A + B)/2 with numpy.linalg.eigh. It checks G against the closed form (1/sqrt 37) [[13, 8], [8, 22]] of the text,
checks det G = 6 and G A^(-1) G = B, checks H <= G <= K by the eigenvalues of the differences, and checks that the
boundary of E(H) lies in E(G) and the boundary of E(G) lies in E(K), by the test p^T N^(-1) p <= 1.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.diag([1.0, 4.0])
B = np.array([[5.0, 4.0], [4.0, 5.0]])


def power(M, r):
    w, V = np.linalg.eigh(M)
    assert np.all(w > 0)
    return V @ np.diag(w ** r) @ V.T


H = 2 * np.linalg.inv(np.linalg.inv(A) + np.linalg.inv(B))
Ah, Aih = power(A, 0.5), power(A, -0.5)
G = Ah @ power(Aih @ B @ Aih, 0.5) @ Ah
K = (A + B) / 2
assert np.allclose(G, np.array([[13, 8], [8, 22]]) / np.sqrt(37))
assert np.isclose(np.linalg.det(G), 6) and np.allclose(G @ np.linalg.inv(A) @ G, B)
assert np.min(np.linalg.eigvalsh(G - H)) > 0 and np.min(np.linalg.eigvalsh(K - G)) > 0
T = np.linspace(0, 2 * np.pi, 361)
CIRC = np.stack([np.cos(T), np.sin(T)])


def ellipse(M):
    return (power(M, 0.5) @ CIRC).T


def inside(pts, N):
    Ni = np.linalg.inv(N)
    return np.all(np.einsum("ki,ij,kj->k", pts, Ni, pts) <= 1 + 1e-12)


EA, EB, EH, EG, EK = map(ellipse, (A, B, H, G, K))
assert inside(EH, G) and inside(EG, K)
assert not inside(EA, B) and not inside(EB, A)

ALT = ("Five ellipses centered at the origin. Two dashed gray ones belong to A, tall and upright, and to B, tilted "
       "along the diagonal; neither contains the other. Three colored ellipses lie between them, one inside the "
       "next: the smallest for the harmonic mean 2(A : B), the middle one, joined by a thin line to its label, for the geometric mean A # B, and the "
       "largest for the arithmetic mean (A + B)/2.")


@figure("a17-psdm-means", size=(FULL, 2.9), alt=ALT)
def means(cv):
    cv.view(-2.9, 2.9, -2.6, 2.6)
    cv.line((-2.9, 0), (2.9, 0))
    cv.line((0, -2.6), (0, 2.6))
    cv.path(EA, closed=True, color="muted", width=style.VECTOR, dash="dashed")
    cv.path(EB, closed=True, color="muted", width=style.VECTOR, dash="dashed")
    for pts, col in ((EH, "series1"), (EG, "series2"), (EK, "series3")):
        cv.path(pts, closed=True, color=col, width=style.CURVE)
    cv.label(EA[90], r"E(A)", pos="above right", color="muted", size="footnotesize")
    cv.label(EB[45], r"E(B)", pos="above right", color="muted", size="footnotesize")
    k = 330
    cv.label((-0.08, -0.55), r"2(A : B)", pos="left", color="series1", size="footnotesize")
    j = int(np.argmax(EG[:, 1] - EG[:, 0]))
    tag = (-2.1, 1.9)
    cv.path([tag, EG[j]], color="series2", width=style.VECTOR)
    cv.label(tag, r"A \mathbin{\#} B", pos="above left", color="series2", size="footnotesize")
    cv.label(EK[k - 10], r"\tfrac12(A + B)", pos="below right", color="series3", size="footnotesize")
