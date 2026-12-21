"""N2, Chapter 11, fig:cov-ellipse-area.

The form x^2 + xy + y^2 = x . A x with A = [[1, 1/2], [1/2, 1]]. (a) The circles |u| = 0.5, 1, 1.5. (b) Their images
under B = Q Lambda^(-1/2), the level curves x . A x = 0.25, 1, 2.25; the ellipse x . A x <= 1 is shaded.

The method: the program builds Q and Lambda from the eigenvectors (1, 1)/sqrt 2 and (1, -1)/sqrt 2 with eigenvalues
3/2 and 1/2, checks B^T A B = I, checks that the image of each circle lies on its level curve, and that the shaded
ellipse has the shoelace area 2 pi / sqrt 3 = pi / sqrt(det A).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1.0, 0.5], [0.5, 1.0]])
Q = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
LAM = np.array([1.5, 0.5])
B = Q @ np.diag(LAM ** -0.5)
assert np.allclose(Q @ np.diag(LAM) @ Q.T, A) and np.allclose(B.T @ A @ B, np.eye(2))
T = np.linspace(0, 2 * math.pi, 241)


def circle(r):
    return np.stack([r * np.cos(T), r * np.sin(T)], axis=1)


def shoelace(p):
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


for r in (0.5, 1.0, 1.5):
    E = circle(r) @ B.T
    assert np.allclose(np.einsum("ij,jk,ik->i", E, A, E), r * r)
E1 = circle(1.0)[:-1] @ B.T
assert abs(shoelace(E1) - 2 * math.pi / math.sqrt(3)) < 1e-3
assert abs(2 * math.pi / math.sqrt(3) - math.pi / math.sqrt(np.linalg.det(A))) < 1e-12
ALT = ("Two panels at the same scale. Left: three circles about the origin of radius 0.5, 1 and 1.5, the middle one "
       "shaded inside, with two perpendicular arrows of length 1. Right: their images, three ellipses about the "
       "origin, long along the line y = -x and short along the line y = x; the middle ellipse is shaded, and the "
       "two arrows go to its half axes.")


@figure("n2-ellipse-area", size=(FULL, 2.5), panels=2, alt=ALT)
def ellipse(a, b):
    a.axes(-2.2, 2.2, -2.2, 2.2, xlabel="u_1", ylabel="u_2", xticks=(-1, 1), yticks=(-1, 1),
           xticklabels=("", ""), yticklabels=("", ""))
    for p, t, pos in (((-1, 0), "-1", "below left"), ((1, 0), "1", "below right"), ((0, -1), "-1", "below left"),
                      ((0, 1), "1", "above left")):
        a.label(p, t, pos=pos, size="footnotesize", gap=2.6)
    a.region([tuple(p) for p in circle(1.0)[:-1]], k=0.8)
    for r in (0.5, 1.0, 1.5):
        a.path([tuple(p) for p in circle(r)], color="accent", width=0.8 if r == 1 else 0.5)
    a.arrow((0, 0), (1, 0), color="ink", width=0.8)
    a.arrow((0, 0), (0, 1), color="ink", width=0.8)
    a.caption = r"circles $\lVert \mathbf{u} \rVert = 0.5, 1, 1.5$"
    b.axes(-2.2, 2.2, -2.2, 2.2, xticks=(-1, 1), yticks=(-1, 1), xticklabels=("", ""), yticklabels=("", ""))
    for p, t, pos in (((-1, 0), "-1", "below left"), ((1, 0), "1", "above right"), ((0, -1), "-1", "below left"),
                      ((0, 1), "1", "above right")):
        b.label(p, t, pos=pos, size="footnotesize", gap=2.6, halo=p == (-1, 0))  # the outer ellipse passes by -1
    b.region([tuple(p) for p in E1], k=0.8)
    for r in (0.5, 1.0, 1.5):
        b.path([tuple(p) for p in circle(r) @ B.T], color="accent", width=0.8 if r == 1 else 0.5)
    b.arrow((0, 0), tuple(B[:, 0]), color="ink", width=0.8)
    b.arrow((0, 0), tuple(B[:, 1]), color="ink", width=0.8)
    b.caption = r"their images under $B$"
