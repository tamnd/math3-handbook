"""A17, Chapter 1, fig:usim-support. A numerical range between its supporting lines at eight angles.

A = [[1, 2, 0], [0, i, 1], [0, 0, -1]]. For theta = k pi/4 the program takes the largest eigenvalue s_k and a top
eigenvector x_k of H_theta = (e^{-i theta} A + e^{i theta} A^*)/2. The line Re(e^{-i theta} z) = s_k supports W(A) at
the point <x_k, A x_k>. The boundary of W(A) comes from 720 angles in the same way. The program checks that each
support point lies on its line, that the boundary and 2000 random values <x, Ax> lie in every half-plane, and that
the eigenvalues 1, i, -1 lie in W(A). The eight lines are drawn between their crossings with the two neighbours.
"""

import numpy as np

from mhb.figlib import FILL, WIDE, figure, style, tint

A = np.array([[1, 2, 0], [0, 1j, 1], [0, 0, -1]], dtype=complex)


def support(T, t):
    H = (np.exp(-1j * t) * T + np.exp(1j * t) * T.conj().T) / 2
    w, V = np.linalg.eigh(H)
    v = V[:, -1]
    return w[-1], np.vdot(v, T @ v)


bd = np.array([support(A, t)[1] for t in np.linspace(0, 2 * np.pi, 720, endpoint=False)])
th = np.arange(8) * np.pi / 4
sup = [support(A, t) for t in th]
for t, (s, z) in zip(th, sup):
    assert abs((np.exp(-1j * t) * z).real - s) < 1e-9
    assert np.all((np.exp(-1j * t) * bd).real <= s + 1e-9)
rng = np.random.default_rng(7)
X = rng.normal(size=(2000, 3)) + 1j * rng.normal(size=(2000, 3))
X /= np.linalg.norm(X, axis=1)[:, None]
vals = np.einsum("ki,ij,kj->k", X.conj(), A, X)
for t, (s, z) in zip(th, sup):
    assert np.all((np.exp(-1j * t) * vals).real <= s + 1e-9)
eig = np.linalg.eigvals(A)
assert np.allclose(sorted(eig, key=lambda z: (z.real, z.imag)), [-1, 1j, 1])


def cross(k, j):
    # The point on the lines k and j: Re(e^{-i th} z) = s for both.
    M = np.array([[np.cos(th[k]), np.sin(th[k])], [np.cos(th[j]), np.sin(th[j])]])
    x, y = np.linalg.solve(M, [sup[k][0], sup[j][0]])
    return x, y


ALT = ("A shaded convex region, the numerical range of a 3 by 3 matrix, inside an octagon made of eight straight "
       "lines. Each line touches the region at one dot. Three hollow dots inside the region mark the eigenvalues "
       "1, i and -1.")


@figure("a17-usim-support", size=(WIDE, 3.0), alt=ALT)
def fig(cv):
    corners = [cross(k, (k + 1) % 8) for k in range(8)]
    xs = [c[0] for c in corners]
    ys = [c[1] for c in corners]
    cv.view(min(xs) - 0.3, max(xs) + 0.3, min(ys) - 0.3, max(ys) + 0.3)
    cv.path([(z.real, z.imag) for z in bd], closed=True, color=None, fill=tint("accent", 0.8), layer=FILL)
    cv.path([(z.real, z.imag) for z in bd], closed=True, color="accent", width=style.CURVE)
    for k in range(8):
        p = np.array(corners[(k - 1) % 8])
        q = np.array(corners[k])
        d = (q - p) / np.linalg.norm(q - p)
        cv.line(tuple(p - 0.25 * d), tuple(q + 0.25 * d), color="ink", width=style.CTRL)
        z = sup[k][1]
        cv.point((z.real, z.imag), r=1.8)
    for z in eig:
        cv.point((z.real, z.imag), hollow=True, r=1.8)
    cv.label((1, 0), r"1", pos="below", size="footnotesize", halo=True)
    cv.label((0, 1), r"i", pos="below", size="footnotesize", halo=True)
    cv.label((-1, 0), r"-1", pos="below", size="footnotesize", halo=True)
