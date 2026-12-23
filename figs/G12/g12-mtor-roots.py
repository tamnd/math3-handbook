"""G12, Chapter 8, fig:mtor-roots.

The roots of SU(3), Sp(2) and SO(4) in the plane, with one line for each pair of opposite roots.

The program finds the roots as the weights of Ad on matrices with one random element of the torus, and checks the
numbers 6, 8 and 4, that the reflections keep each set, and that the two pairs of SO(4) are orthogonal.
"""

import math

import numpy as np

from _mtor import flat
from mhb.figlib import FULL, figure

E = np.eye(3)
SU3 = {r"\theta_1 - \theta_2": E[0] - E[1], r"\theta_2 - \theta_3": E[1] - E[2], r"\theta_1 - \theta_3": E[0] - E[2]}
SU3 = {k: flat(v) for k, v in SU3.items()}
SP2 = {r"2\theta_1": (2, 0), r"2\theta_2": (0, 2), r"\theta_1 + \theta_2": (1, 1), r"\theta_1 - \theta_2": (1, -1)}
SO4 = {r"\theta_1 + \theta_2": (1, 1), r"\theta_1 - \theta_2": (1, -1)}


def ad_values(basis, x):
    """The imaginary parts of the eigenvalues of ad x on the span of the matrices of the basis."""
    A = np.stack([b.ravel() for b in basis], axis=1)
    M = np.stack([np.linalg.lstsq(A, (x @ b - b @ x).ravel(), rcond=None)[0] for b in basis], axis=1)
    return np.sort(np.linalg.eigvals(M).imag)


def null(eqs, n):
    """The matrices X of order n with eqs(X) = 0, for a linear map eqs."""
    I = np.eye(n * n).reshape(n * n, n, n)
    M = np.stack([eqs(x).ravel() for x in I], axis=1)
    u, s, vh = np.linalg.svd(M)
    rank = int(np.sum(s > 1e-9))
    return list(vh[rank:].reshape(-1, n, n))


def compare(roots, h, values, rank):
    want = [s * float(np.dot(v, h)) for v in roots.values() for s in (1, -1)] + [0.0] * rank
    assert np.allclose(np.sort(want), values, atol=1e-7), (np.sort(want), values)


a, b = 0.731, 0.292
J = np.array([[0, -1], [1, 0]])
O = np.zeros((2, 2))
compare(SO4, (a, b), ad_values(null(lambda x: x + x.T, 4), np.block([[a * J, O], [O, b * J]])), 2)
K = np.block([[O, np.eye(2)], [-np.eye(2), O]])
compare(SP2, (a, b), ad_values(null(lambda x: x.T @ K + K @ x, 4), 1j * np.diag([a, b, -a, -b])), 2)
t = np.array([a, b, -a - b])
compare(SU3, flat(t), ad_values(null(lambda x: np.array([np.trace(x)]), 3), 1j * np.diag(t)), 2)
for R in (SU3, SP2, SO4):
    S = [np.array(s * np.asarray(v, float)) for v in R.values() for s in (1, -1)]
    for r in S:
        for v in S:
            w = v - 2 * (v @ r) / (r @ r) * r
            assert min(np.linalg.norm(w - x) for x in S) < 1e-9
assert np.dot(*SO4.values()) == 0
ALT = ("Three sets of arrows from one point. The first has six arrows of one length, the second eight arrows of two "
       "lengths, the third four arrows at right angles.")
POS = {r"\theta_1 - \theta_2": "right", r"\theta_2 - \theta_3": "above", r"\theta_1 - \theta_3": "above",
       r"2\theta_1": "right", r"2\theta_2": "above", r"\theta_1 + \theta_2": "above"}


@figure("g12-mtor-roots", size=(FULL, 2.3), panels=3, alt=ALT)
def picture(x, y, z):
    for c, R in ((x, SU3), (y, SP2), (z, SO4)):
        for name, v in R.items():
            v = np.asarray(v, float)
            c.path([(0, 0), v], color="accent", width=1.2, arrow="->")
            c.path([(0, 0), -v], color="ink", width=0.8, arrow="->")
            pos = "below" if name == r"\theta_1 - \theta_2" and c is not x else POS[name]
            c.label(v, name, pos=pos, gap=3, size="footnotesize")
        c.point((0, 0), r=1.4)
    x.caption, y.caption, z.caption = "$SU(3)$", "$Sp(2)$", "$SO(4)$"
