"""A17, Chapter 4, fig:shor-hexagon. The diagonals of random Hermitian matrices with the eigenvalues 3, 1, 0.

The program draws 2000 unitary matrices U from the Haar measure (the QR factorization of a complex Gaussian matrix,
with the phases of the diagonal of R moved into Q) and computes the diagonal of U diag(3, 1, 0) U^*. As in
a17-majz-hexagon, it views the plane x_1 + x_2 + x_3 = 4 with the orthonormal basis u = (1, -1, 0)/sqrt 2 and
v = (1, 1, -2)/sqrt 6. The method: the program checks that each U is unitary, that each matrix has the eigenvalues
3, 1, 0, that each diagonal is real with the sum 4 and is majorized by (3, 1, 0), and that some diagonal lies within
0.4 of each of the six corners.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

LAM = np.array([3.0, 1.0, 0.0])
N = 2000
U_ = np.array([1, -1, 0]) / np.sqrt(2)
V_ = np.array([1, 1, -2]) / np.sqrt(6)
rng = np.random.default_rng(4)


def flat(p):
    p = np.asarray(p, float)
    return np.array([p @ U_, p @ V_])


def haar(n):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def majorized(x, y):
    xs, ys = np.sort(x)[::-1], np.sort(y)[::-1]
    return np.isclose(xs.sum(), ys.sum()) and bool(np.all(np.cumsum(xs) <= np.cumsum(ys) + 1e-9))


DIAG = []
for _ in range(N):
    U = haar(3)
    assert np.allclose(U.conj().T @ U, np.eye(3))
    A = U @ np.diag(LAM) @ U.conj().T
    assert np.allclose(np.linalg.eigvalsh(A)[::-1], LAM)
    d = np.diag(A)
    assert np.allclose(d.imag, 0)
    assert majorized(d.real, LAM)
    DIAG.append(d.real)
DIAG = np.array(DIAG)
PTS = np.array([flat(d) for d in DIAG])

PERMS = sorted(set(itertools.permutations((3, 1, 0))))
CEN = flat((4 / 3, 4 / 3, 4 / 3))
CORNERS = {p: flat(p) for p in PERMS}
ORDER = sorted(PERMS, key=lambda p: np.arctan2(*(CORNERS[p] - CEN)[::-1]))
HEX = [CORNERS[p] for p in ORDER]
assert len(HEX) == 6
for p in PERMS:
    assert np.min(np.linalg.norm(PTS - CORNERS[p], axis=1)) < 0.4, p
LAB = {p: "(" + ", ".join(map(str, p)) + ")" for p in PERMS}

ALT = ("A shaded hexagon in the plane with six corners labeled by the permutations of (3, 1, 0). Inside it lie 2000 "
       "small dots, the diagonals of random complex Hermitian matrices with the eigenvalues 3, 1 and 0. The dots fill "
       "the hexagon, more thinly near its edges, and no dot lies outside. A hollow "
       "dot marks the center (4/3, 4/3, 4/3).")


@figure("a17-shor-hexagon", size=(FULL, 2.6), alt=ALT)
def hexagon(cv):
    cv.region(HEX, color="accent", k=0.9, edge="ink")
    cv.scatter(PTS, color="accent", r=0.7)
    for p in PERMS:
        q = CORNERS[p]
        d = q - CEN
        cv.point(q, LAB[p], pos=float(np.degrees(np.arctan2(d[1], d[0]))), size="footnotesize")
    cv.point(CEN, r"(\tfrac43, \tfrac43, \tfrac43)", pos="below", hollow=True, size="footnotesize", halo=True)
