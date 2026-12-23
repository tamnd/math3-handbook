"""G12, Chapter 10, fig:ccls-dual.

The roots and the coroots of SO(5) and of Sp(2) among the points of Z^2.

The program finds the roots as weights of Ad on random elements of the tori, computes the coroots as
2 alpha / (alpha, alpha), and checks the pairing 2, the reflections, and that the data are dual.
"""

import numpy as np

from mhb.figlib import FULL, figure

SHORT = [(1, 0), (0, 1), (-1, 0), (0, -1)]
DIAG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
LONG = [(2 * a, 2 * b) for a, b in SHORT]
SO5, SP2 = SHORT + DIAG, LONG + DIAG


def coroots(R):
    return [tuple(int(round(2 * x / (a[0] ** 2 + a[1] ** 2))) for x in a) for a in R]


assert sorted(coroots(SO5)) == sorted(SP2) and sorted(coroots(SP2)) == sorted(SO5)
for R in (SO5, SP2):
    for a, v in zip(R, coroots(R)):
        assert np.dot(a, v) == 2
        assert sorted(tuple(np.array(x) - np.dot(x, v) * np.array(a)) for x in R) == sorted(R)


def weights(X, S, n):
    """The imaginary eigenvalues of ad X on {Y : Y^T S + S Y = 0}."""
    I = np.eye(n * n).reshape(n * n, n, n)
    M = np.stack([(y.T @ S + S @ y).ravel() for y in I], axis=1)
    _, s, vh = np.linalg.svd(M)
    B = vh[int(np.sum(s > 1e-9)):].reshape(-1, n, n)
    A = B.reshape(len(B), -1).T
    ad = np.stack([np.linalg.lstsq(A, (X @ b - b @ X).ravel().astype(complex), rcond=None)[0] for b in B], axis=1)
    return np.sort(np.linalg.eigvals(ad).imag)


t = np.array([0.83, 0.31])
J = np.array([[0, -1], [1, 0]])
X5 = np.zeros((5, 5))
X5[:2, :2], X5[2:4, 2:4] = t[0] * J, t[1] * J
O = np.zeros((2, 2))
K = np.block([[O, np.eye(2)], [-np.eye(2), O]])
for R, w in ((SO5, weights(X5, np.eye(5), 5)), (SP2, weights(1j * np.diag([*t, *-t]), K, 4))):
    assert np.allclose(np.sort([np.dot(a, t) for a in R] + [0, 0]), w, atol=1e-7)
ALT = ("Four sets of eight arrows on a grid of points. In the first and the fourth the arrows along the axes have length "
       "1, in the second and the third they have length 2. The diagonal arrows are the same in all.")


@figure("g12-ccls-dual", size=(FULL, 1.75), panels=4, alt=ALT)
def picture(a, b, c, d):
    for p, R, name in ((a, SO5, "roots of $SO(5)$"), (b, coroots(SO5), "its coroots"), (c, SP2, "roots of $Sp(2)$"),
                       (d, coroots(SP2), "its coroots")):
        for x in range(-2, 3):
            for y in range(-2, 3):
                p.point((x, y), color="muted", r=1.0)
        for v in R:
            v = np.array(v, float)
            axis = 0 in v
            p.path([(0, 0), v * (1 - 0.1 / np.linalg.norm(v))], color="accent" if axis else "ink",
                   width=1.2 if axis else 0.8, arrow="->")
        p.caption = name
