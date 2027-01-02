"""A17, Chapter 7, fig:psdm-shadow. The order A <= B seen in the shadows of the ellipses E(A) and E(B) on a line.

For a real positive definite M, E(M) = {M^(1/2) u : |u| <= 1}, and the largest value of z^T w over w in E(M) is
(z^T M z)^(1/2). The picture takes z = (1, 0), A = [[1, 1/2], [1/2, 1/2]] and B = [[9/4, 1/2], [1/2, 1]]. So
B - A = diag(5/4, 1/2) is positive definite, and the shadows on a horizontal line are [-1, 1] and [-3/2, 3/2].
The method: the program computes the square roots with numpy.linalg.eigh and the touching points M z / (z^T M z)^(1/2).
It checks that these points lie on the ellipses, that no point of an ellipse has a larger first coordinate, and that
p^T B^(-1) p < 1 for every drawn point p of E(A). The line of the shadows is drawn below the ellipses.
"""

import numpy as np

from mhb.figlib import FILL, FULL, figure, style, tint

A = np.array([[1.0, 0.5], [0.5, 0.5]])
B = np.array([[2.25, 0.5], [0.5, 1.0]])
Z = np.array([1.0, 0.0])


def root(M):
    w, V = np.linalg.eigh(M)
    assert np.all(w > 0)
    return V @ np.diag(np.sqrt(w)) @ V.T


T = np.linspace(0, 2 * np.pi, 241)
CIRC = np.stack([np.cos(T), np.sin(T)])
EA, EB = (root(A) @ CIRC).T, (root(B) @ CIRC).T
assert np.all(np.linalg.eigvalsh(B - A) > 0)
assert np.all(np.einsum("ij,jk,ik->i", EA, np.linalg.inv(B), EA) < 1)


def touch(M, curve):
    h = np.sqrt(Z @ M @ Z)
    p = M @ Z / h
    assert np.isclose(p @ np.linalg.inv(M) @ p, 1) and np.isclose(p[0], h)
    assert np.max(curve[:, 0]) <= h + 1e-12
    return h, p


HA, PA = touch(A, EA)
HB, PB = touch(B, EB)
assert np.isclose(HA, 1) and np.isclose(HB, 1.5)

YA, YB = -1.5, -2.05
ALT = ("A tilted ellipse E(A) lies inside a larger tilted ellipse E(B). An arrow z points to the right from the common "
       "center. Dashed vertical lines go down from the leftmost and rightmost points of each ellipse. They end at two "
       "horizontal bars below, a short bar for E(A) and a longer bar for E(B) with the same middle.")


@figure("a17-psdm-shadow", size=(0.62 * FULL, 2.45), alt=ALT)
def shadow(cv):
    cv.view(-2.35, 2.35, -2.5, 1.2)
    cv.path(EB, closed=True, color=None, fill=tint("muted", 0.85), layer=FILL)
    cv.path(EB, closed=True, color="ink", width=style.VECTOR)
    cv.path(EA, closed=True, color="accent", width=style.VECTOR)
    for p, y, col in ((PB, YB, "ink"), (PA, YA, "accent")):
        for q in (p, -p):
            cv.segment(q, (q[0], y), color="muted", dash="dashed")
            cv.point(q, r=1.6, color=col)
    cv.segment((-HB, YB), (HB, YB), color="ink", width=2.0)
    cv.segment((-HA, YA), (HA, YA), color="accent", width=2.0)
    cv.arrow((0, 0), (0.55, 0))
    cv.label((0.55, 0), r"z", pos="above", size="footnotesize")
    cv.label((0.5, -0.47), r"E(A)", pos="center", color="accent", size="footnotesize")
    cv.label((-0.75, 0.55), r"E(B)", pos="above left", size="footnotesize")
    cv.label((0, YA), r"2(z^{\mathsf T}Az)^{1/2}", pos="above", color="accent", size="footnotesize")
    cv.label((0, YB), r"2(z^{\mathsf T}Bz)^{1/2}", pos="below", size="footnotesize")
