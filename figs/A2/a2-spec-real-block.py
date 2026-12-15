"""A2, Chapter 9, fig:spec-real-block. A normal real block and a matrix that is not normal, with the same eigenvalues.

Both matrices have the eigenvalues 1 + i and 1 - i. Panel (a): N = [[1, -1], [1, 1]] is normal; it turns each vector
by 45 degrees and stretches it by sqrt 2, so the eight marked points of the unit circle go to eight points of the
circle of radius sqrt 2. Panel (b): M = [[1, -2], [0.5, 1]] is not normal, and the unit circle goes to an ellipse.
The method: the program checks the eigenvalues, that N is normal and M is not, that |Nx| = sqrt 2 |x| for the eight
points, and that the image of the circle under M has the axes sigma_1 > sigma_2 from the singular values of M.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

N = np.array([[1.0, -1.0], [1.0, 1.0]])
M = np.array([[1.0, -2.0], [0.5, 1.0]])
for A in (N, M):
    assert np.allclose(np.sort_complex(np.linalg.eigvals(A)), [1 - 1j, 1 + 1j])
assert np.allclose(N.T @ N, N @ N.T) and not np.allclose(M.T @ M, M @ M.T)
ang = np.arange(8) * np.pi / 4
pts = np.stack([np.cos(ang), np.sin(ang)])
assert np.allclose(np.linalg.norm(N @ pts, axis=0), np.sqrt(2))
s = np.linalg.svd(M, compute_uv=False)
assert s[0] > 2.3 and s[1] < 0.9
ts = np.linspace(0, 2 * np.pi, 241)
circle = np.stack([np.cos(ts), np.sin(ts)])
R = 2.55

ALT = ("Two panels with a grey unit circle and eight black points on it. Left: each point is joined to a coloured "
       "point on a larger coloured circle, turned by 45 degrees. Right: the coloured points lie on a long tilted "
       "ellipse instead.")


def panel(cv, A):
    cv.view(-R, R, -R, R)
    img = A @ circle
    cv.path(list(zip(*img)), color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.9))
    cv.path(list(zip(*circle)), color="muted", width=style.VECTOR, closed=True)
    for x, y in zip(pts.T, (A @ pts).T):
        cv.construction(tuple(x), tuple(y))
        cv.point(tuple(x), r=1.4)
        cv.point(tuple(y), color="accent", r=1.6)
    cv.point((0, 0), r=1.0)


@figure("a2-spec-real-block", size=(FULL, 2.5), panels=2, alt=ALT)
def real_block(a, b):
    panel(a, N)
    a.caption = r"$N = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$, normal"
    panel(b, M)
    b.caption = r"$M = \begin{pmatrix} 1 & -2 \\ 0.5 & 1 \end{pmatrix}$, not normal"
