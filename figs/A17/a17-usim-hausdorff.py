"""A17, Chapter 1, fig:usim-hausdorff. The reduction of the Toeplitz-Hausdorff theorem to two dimensions.

A = [[2, 1, 0], [0, i, 2], [0, 0, -1]]. The unit vectors x = (1, 1, 0)/sqrt 2 and y = (0, 0, 1) give the points
p = <x, Ax> = (3 + i)/2 and q = <y, Ay> = -1. Q has an orthonormal basis of span(x, y) as columns, and B = Q^* A Q.
The program draws W(A) and W(B) from the top eigenvectors of H_theta at 720 angles. It checks that p and q are values of
the form of B, that every boundary point of W(B) lies in each supporting half-plane of W(A) (so W(B) lies in W(A)),
that the boundary of W(B) has the distance sum of an ellipse with the eigenvalues of B as foci, and that the
midpoint of p and q lies in W(B).
"""

import numpy as np

from mhb.figlib import FILL, WIDE, figure, style, tint

A = np.array([[2, 1, 0], [0, 1j, 2], [0, 0, -1]], dtype=complex)
x = np.array([1, 1, 0]) / np.sqrt(2)
y = np.array([0, 0, 1], dtype=complex)
p = np.vdot(x, A @ x)
q = np.vdot(y, A @ y)
assert np.isclose(p, 1.5 + 0.5j) and np.isclose(q, -1)
Q, _ = np.linalg.qr(np.stack([x, y], axis=1))
assert np.allclose(Q.conj().T @ Q, np.eye(2))
B = Q.conj().T @ A @ Q
for v, z in ((x, p), (y, q)):
    xi = Q.conj().T @ v
    assert np.isclose(np.linalg.norm(xi), 1) and np.isclose(np.vdot(xi, B @ xi), z)


def support(T, t):
    H = (np.exp(-1j * t) * T + np.exp(1j * t) * T.conj().T) / 2
    w, V = np.linalg.eigh(H)
    v = V[:, -1]
    return w[-1], np.vdot(v, T @ v)


ts = np.linspace(0, 2 * np.pi, 720, endpoint=False)
sA = [support(A, t) for t in ts]
bdA = np.array([z for _, z in sA])
bdB = np.array([support(B, t)[1] for t in ts])
for t, (s, _) in zip(ts, sA):
    assert np.all((np.exp(-1j * t) * bdB).real <= s + 1e-9)
f1, f2 = np.linalg.eigvals(B)
dsum = abs(bdB - f1) + abs(bdB - f2)
assert np.allclose(dsum, dsum[0])
mid = (p + q) / 2
assert abs(mid - f1) + abs(mid - f2) < dsum[0]
assert dsum[0] > abs(f1 - f2) + 0.2  # a proper ellipse, not a segment

ALT = ("A light shaded convex region W(A), and inside it a darker elliptical disc W(B). Two dots p and q lie in the "
       "dark disc, and the segment between them lies in the dark disc too.")


@figure("a17-usim-hausdorff", size=(WIDE, 3.0), alt=ALT)
def fig(cv):
    xs, ys = bdA.real, bdA.imag
    cv.view(xs.min() - 0.3, xs.max() + 0.3, ys.min() - 0.3, ys.max() + 0.3)
    cv.path([(z.real, z.imag) for z in bdA], closed=True, color=None, fill=tint("accent", 0.88), layer=FILL)
    cv.path([(z.real, z.imag) for z in bdA], closed=True, color="accent", width=style.CURVE)
    cv.path([(z.real, z.imag) for z in bdB], closed=True, color=None, fill=tint("accent", 0.6), layer=FILL)
    cv.path([(z.real, z.imag) for z in bdB], closed=True, color="ink", width=style.VECTOR)
    cv.segment((p.real, p.imag), (q.real, q.imag), color="ink", width=style.VECTOR)
    cv.point((p.real, p.imag), r"p", pos="above", r=1.8)
    cv.point((q.real, q.imag), r"q", pos="left", r=1.8)
    cv.label((xs.max() - 0.3, ys.max() - 0.3), r"W(A)", pos="center", halo=True)
