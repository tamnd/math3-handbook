"""A17, Chapter 1, fig:usim-opening. Two similar matrices with the eigenvalues 1 and 2 that are not unitarily similar.

Panel (a): D = diag(1, 2) maps the unit circle to an ellipse with the semi-axes 2 and 1 on the eigenlines. Panel (b):
A = [[1, 1], [0, 2]] has the same eigenvalues, with the eigenvectors (1, 0) and (1, 1) at 45 degrees, and its ellipse
has the semi-axes sqrt(3 + sqrt 5) and sqrt(3 - sqrt 5). The method: the program checks the eigenvectors, the
similarity S D S^-1 = A, the singular values, and the sums of their squares 5 and 6 (the squared Frobenius norms).
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

D = np.diag([1.0, 2.0])
A = np.array([[1.0, 1.0], [0.0, 2.0]])
S = np.array([[1.0, 1.0], [0.0, 1.0]])
assert np.allclose(S @ D @ np.linalg.inv(S), A)
for M, vecs in ((D, [(1, 0), (0, 1)]), (A, [(1, 0), (1, 1)])):
    for lam, v in zip((1, 2), vecs):
        assert np.allclose(M @ np.array(v, float), lam * np.array(v, float))
sD = np.linalg.svd(D, compute_uv=False)
sA = np.linalg.svd(A, compute_uv=False)
assert np.allclose(sD, [2, 1])
assert np.allclose(sA, [np.sqrt(3 + np.sqrt(5)), np.sqrt(3 - np.sqrt(5))])
assert np.isclose(np.sum(sD**2), 5) and np.isclose(np.sum(sA**2), 6)
assert np.isclose(np.sum(A**2), 6) and np.isclose(np.sum(D**2), 5)

ts = np.linspace(0, 2 * np.pi, 241)
circle = np.stack([np.cos(ts), np.sin(ts)])
R = 2.7

ALT = ("Two panels. Each shows a grey unit circle, a coloured ellipse that is its image, and two dashed lines through "
       "the origin, the eigenlines. Left: the lines are the coordinate axes and they are the axes of the ellipse, "
       "with the semi-axes 2 and 1. Right: the lines meet at 45 degrees, and the ellipse is longer, thinner and "
       "tilted away from both lines.")


def panel(cv, M, vecs):
    cv.view(-R, R, -R, R)
    img = M @ circle
    cv.path(list(zip(*img)), color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.88))
    cv.path(list(zip(*circle)), color="muted", width=style.VECTOR, closed=True)
    for (lam, v, name, pos) in vecs:
        u = np.array(v, float) / np.linalg.norm(v)
        cv.line(tuple(-2.5 * u), tuple(2.5 * u), color="ink", dash="dashed")
        cv.arrow((0, 0), tuple(lam * u), color="ink")
        # The label sits inside the ellipse, between the grey circle and the tip, away from both curves.
        cv.label(tuple((0.5 if lam == 1 else 0.78) * lam * u), name, pos=pos, halo=True)
    cv.point((0, 0), r=1.2)


@figure("a17-usim-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    panel(a, D, [(1, (1, 0), r"e_1", "below"), (2, (0, 1), r"2e_2", "right")])
    a.caption = r"$D = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$, normal"
    panel(b, A, [(1, (1, 0), r"u_1", "below"), (2, (1, 1), r"2u_2", "above left")])
    b.caption = r"$A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$, not normal"
