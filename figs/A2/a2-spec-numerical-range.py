"""A2, Chapter 9, fig:spec-numerical-range. The numerical range of a normal matrix and of a matrix that is not normal.

Both matrices have the eigenvalues 1.5 + i, -1 + 0.8i, -1.2 - 0.9i and 0.8 - 1.2i. Panel (a): T_1 = Q diag(lambda) Q^*
with a random unitary Q (seed 6) is normal, and its numerical range W(T_1) is the polygon with the eigenvalues as
corners. Panel (b): T_2 is upper triangular with the eigenvalues on the diagonal and 0.8 in each place above it; its
numerical range is a larger convex set around the same polygon (dashed). The method: for 720 angles t the program
takes a unit eigenvector v of the largest eigenvalue of the Hermitian part of e^{-it}T, and the point <v, Tv> is on
the boundary of W(T) (Toeplitz and Hausdorff). It checks that the support function of W(T_1) equals that of the
polygon, and that the support function of W(T_2) is at least as large and larger somewhere.
"""

import numpy as np

from mhb.figlib import FILL, FULL, figure, style, tint

lam = np.array([1.5 + 1j, -1 + 0.8j, -1.2 - 0.9j, 0.8 - 1.2j])
n = len(lam)
rng = np.random.default_rng(6)
Q, _ = np.linalg.qr(rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)))
T1 = Q @ np.diag(lam) @ Q.conj().T
T2 = np.diag(lam) + np.triu(0.8 * np.ones((n, n)), 1)
assert np.allclose(T1 @ T1.conj().T, T1.conj().T @ T1)
assert not np.allclose(T2 @ T2.conj().T, T2.conj().T @ T2)
assert np.allclose(np.sort_complex(np.linalg.eigvals(T2)), np.sort_complex(lam))
ts = np.linspace(0, 2 * np.pi, 721)


def boundary(T):
    pts = []
    for t in ts:
        S = np.exp(-1j * t) * T
        w, V = np.linalg.eigh((S + S.conj().T) / 2)
        v = V[:, -1]
        pts.append(np.vdot(v, T @ v))
    return np.array(pts)


b1, b2 = boundary(T1), boundary(T2)
hull = lam[np.argsort(np.angle(lam))]
for t in ts:
    e = np.exp(-1j * t)
    h = max((e * lam).real)
    assert abs(max((e * b1).real) - h) < 1e-9
    assert max((e * b2).real) >= h - 1e-9
assert max(max((np.exp(-1j * t) * b2).real) - max((np.exp(-1j * t) * lam).real) for t in ts) > 0.3

ALT = ("Two complex planes with the same four dots, the eigenvalues. Left: a coloured quadrilateral with the four dots "
       "as its corners. Right: a larger coloured oval region that contains the dashed quadrilateral of the four dots.")
R = 2.5


def plane(cv):
    cv.view(-R, R, -R, R)
    cv.axes(-R + 0.2, R - 0.4, -R + 0.2, R - 0.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}",
            xticks=(), yticks=(), zero="")


@figure("a2-spec-numerical-range", size=(FULL, 2.6), panels=2, alt=ALT)
def numerical_range(a, b):
    plane(a)
    a.path([(z.real, z.imag) for z in hull], closed=True, color=None, fill=tint("accent", 0.8), layer=FILL)
    a.path([(z.real, z.imag) for z in hull], closed=True, color="accent", width=style.CURVE)
    for z in lam:
        a.point((z.real, z.imag), r=1.8)
    a.caption = r"$W(T_1)$, $T_1$ normal"
    plane(b)
    b.path([(z.real, z.imag) for z in b2], closed=True, color=None, fill=tint("accent", 0.8), layer=FILL)
    b.path([(z.real, z.imag) for z in b2], closed=True, color="accent", width=style.CURVE)
    b.path([(z.real, z.imag) for z in hull], closed=True, color="ink", width=style.CTRL, dash="dashed")
    for z in lam:
        b.point((z.real, z.imag), r=1.8)
    b.caption = r"$W(T_2)$, $T_2$ not normal"
