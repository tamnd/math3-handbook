"""A2, Chapter 9, fig:spec-square-root. A positive matrix and its positive square root.

P = [[5, 4], [4, 5]] has the eigenvalues 9 and 1 on the lines of (1, 1) and (1, -1). Its positive square root
R = [[2, 1], [1, 2]] has the eigenvalues 3 and 1 on the same lines. The figure shows the unit circle (grey), its image
under R (coloured) and its image under P = R^2 (black). The method: the program checks R^2 = P, that R is symmetric
with positive eigenvalues, and that the other symmetric square roots [[1, 2], [2, 1]] and the two negatives are not
positive.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

P = np.array([[5.0, 4.0], [4.0, 5.0]])
R = np.array([[2.0, 1.0], [1.0, 2.0]])
assert np.allclose(R @ R, P) and np.allclose(np.linalg.eigvalsh(R), [1, 3])
for X in (-R, np.array([[1.0, 2.0], [2.0, 1.0]]), -np.array([[1.0, 2.0], [2.0, 1.0]])):
    assert np.allclose(X @ X, P) and np.linalg.eigvalsh(X).min() < 0
ts = np.linspace(0, 2 * np.pi, 241)
circle = np.stack([np.cos(ts), np.sin(ts)])
d = np.array([1, 1]) / np.sqrt(2)

ALT = ("A grey unit circle inside a coloured ellipse, inside a long thin black ellipse. All three share the diagonal "
       "axes. Three dots on the rising diagonal, one on each curve, lie at the distances 1, 3 and 9 from the centre.")


@figure("a2-spec-square-root", size=(WIDE, 2.6), alt=ALT)
def square_root(cv):
    cv.view(-6.6, 6.6, -6.6, 6.6)
    cv.line((0, 0), (1, 1), color="muted", dash="dashed")
    cv.line((0, 0), (1, -1), color="muted", dash="dashed")
    cv.path(list(zip(*(P @ circle))), color="ink", width=style.VECTOR, closed=True)
    cv.path(list(zip(*(R @ circle))), color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.85))
    cv.path(list(zip(*circle)), color="muted", width=style.VECTOR, closed=True)
    cv.label(tuple(9 * d), "P", pos="above left")
    cv.label(tuple(3 * d), "R", pos="above left", color="accent")
    cv.point(tuple(d), r=1.4)
    cv.point(tuple(3 * d), color="accent", r=1.6)
    cv.point(tuple(9 * d), r=1.6)
