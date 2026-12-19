"""A2, Chapter 9, fig:spec-opening. Two matrices with the eigenvalues 1 and 3, one normal and one not.

Panel (a): N = [[2, 1], [1, 2]] is symmetric, so it is normal. Its eigenvectors (1, -1) and (1, 1) are orthogonal, and
the unit circle goes to an ellipse whose axes lie on the two eigenlines. Panel (b): M = [[1, 2], [0, 3]] has the same
eigenvalues 1 and 3, with the eigenvectors (1, 0) and (1, 1) at an angle of 45 degrees, and the axes of its ellipse
lie on neither eigenline. The method: the program checks the eigenvalues and eigenvectors, that N is normal and M is
not, and that the axes of the ellipse of N (the singular vectors) are the eigenvectors and those of M are not.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

N = np.array([[2.0, 1.0], [1.0, 2.0]])
M = np.array([[1.0, 2.0], [0.0, 3.0]])
normal = lambda A: np.allclose(A.T @ A, A @ A.T)
assert normal(N) and not normal(M)
for A, vecs in ((N, [(1, -1), (1, 1)]), (M, [(1, 0), (1, 1)])):
    for lam, v in zip((1, 3), vecs):
        assert np.allclose(A @ np.array(v, float), lam * np.array(v, float))
W, s, Vt = np.linalg.svd(N)
assert np.allclose(s, [3, 1]) and abs(abs(Vt[0] @ np.array([1, 1])) / np.sqrt(2) - 1) < 1e-12
W, s, Vt = np.linalg.svd(M)
assert min(abs(abs(Vt[0] @ v) / np.linalg.norm(v) - 1) for v in (np.array([1, 0]), np.array([1, 1]))) > 0.05

ts = np.linspace(0, 2 * np.pi, 241)
circle = np.stack([np.cos(ts), np.sin(ts)])
R = 3.9

ALT = ("Two panels. Each shows a grey unit circle, a coloured ellipse that is its image, and two dashed lines through "
       "the origin, the eigenlines. Left: the lines are perpendicular and they are the axes of the ellipse. Right: "
       "the lines meet at 45 degrees and the ellipse is tilted away from both.")


def panel(cv, A, vecs):
    cv.view(-R, R, -R, R)
    img = A @ circle
    cv.path(list(zip(*img)), color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.88))
    cv.path(list(zip(*circle)), color="muted", width=style.VECTOR, closed=True)
    for (lam, v, name, *pos) in vecs:
        u = np.array(v, float) / np.linalg.norm(v)
        cv.line((0, 0), tuple(u), color="ink", dash="dashed")
        cv.arrow((0, 0), tuple(lam * u), color="ink", label=name, pos=pos[0] if pos else "auto")
    cv.point((0, 0), r=1.2)


@figure("a2-spec-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    # The tips lie on the ellipse and on the dashed lines, so the labels go in the gaps between them.
    panel(a, N, [(1, (1, -1), r"u_1", -15), (3, (1, 1), r"3u_2", 5)])
    a.right_angle((0, 0), (1, -1), (1, 1), s=5)
    a.caption = r"$N = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, normal"
    panel(b, M, [(1, (1, 0), r"v_1"), (3, (1, 1), r"3v_2")])
    b.caption = r"$M = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$, not normal"
