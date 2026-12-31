"""A17, Chapter 1, fig:usim-ellipse. The numerical range of a 2 x 2 matrix is an elliptical disc with the eigenvalues
as foci.

A = [[1 + i, 2], [0, 2 - i]] has the eigenvalues 1 + i and 2 - i and c^2 = tr A^*A - |l1|^2 - |l2|^2 = 4. The program
draws the boundary of W(A) from the top eigenvectors of H_theta at 720 angles and checks that each boundary point has
the distance sum 3 to the foci, the length of the major axis sqrt(|l1 - l2|^2 + c^2). It checks that 200 random
values <x, Ax> have a distance sum at most 3, and that the axes have the lengths 3 and 2.
"""

import numpy as np

from mhb.figlib import FILL, WIDE, figure, style, tint

A = np.array([[1 + 1j, 2], [0, 2 - 1j]])
l1, l2 = 1 + 1j, 2 - 1j
assert np.allclose(sorted(np.linalg.eigvals(A), key=lambda z: z.real), [l1, l2])
c = np.sqrt(np.trace(A.conj().T @ A).real - abs(l1) ** 2 - abs(l2) ** 2)
assert np.isclose(c, 2)
major = np.sqrt(abs(l1 - l2) ** 2 + c**2)
assert np.isclose(major, 3)


def support_point(T, t):
    H = (np.exp(-1j * t) * T + np.exp(1j * t) * T.conj().T) / 2
    w, V = np.linalg.eigh(H)
    v = V[:, -1]
    return np.vdot(v, T @ v)


bd = np.array([support_point(A, t) for t in np.linspace(0, 2 * np.pi, 720, endpoint=False)])
assert np.allclose(abs(bd - l1) + abs(bd - l2), major)
rng = np.random.default_rng(3)
X = rng.normal(size=(200, 2)) + 1j * rng.normal(size=(200, 2))
X /= np.linalg.norm(X, axis=1)[:, None]
vals = np.einsum("ki,ij,kj->k", X.conj(), A, X)
assert np.all(abs(vals - l1) + abs(vals - l2) <= major + 1e-9)
m = (l1 + l2) / 2
u = (l1 - l2) / abs(l1 - l2)
ends_major = (m - major / 2 * u, m + major / 2 * u)
ends_minor = (m - c / 2 * 1j * u, m + c / 2 * 1j * u)
for e in ends_major + ends_minor:
    assert np.min(abs(bd - e)) < 0.02
assert np.isclose(abs(ends_major[1] - ends_major[0]), 3) and np.isclose(abs(ends_minor[1] - ends_minor[0]), 2)

ALT = ("A shaded elliptical disc, tilted, with two dashed segments for its axes, of lengths 3 and 2. The foci are "
       "marked as the eigenvalues lambda 1 = 1 + i at the upper left and lambda 2 = 2 - i at the lower right. Many "
       "gray dots fill the disc.")


@figure("a17-usim-ellipse", size=(WIDE, 3.0), alt=ALT)
def fig(cv):
    cv.view(-0.1, 3.1, -1.9, 1.9)
    cv.axes(-0.1, 3.1, -1.9, 1.9, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
            zero="")
    cv.path([(z.real, z.imag) for z in bd], closed=True, color=None, fill=tint("accent", 0.85), layer=FILL)
    cv.path([(z.real, z.imag) for z in bd], closed=True, color="accent", width=style.CURVE)
    # A dot under one of the two labels is not drawn.
    free = [z for z in vals if not (0.98 < z.real < 1.4 and abs(z.imag - 1) < 0.2)
            and not (1.6 < z.real < 2.02 and abs(z.imag + 1) < 0.2)]
    cv.scatter([(z.real, z.imag) for z in free], color="muted", r=0.6)
    for p, q in (ends_major, ends_minor):
        cv.segment((p.real, p.imag), (q.real, q.imag), color="ink", width=style.CTRL, dash="dashed")
    cv.point((l1.real, l1.imag), r"\lambda_1", pos="right", r=1.8, gap=5)
    cv.point((l2.real, l2.imag), r"\lambda_2", pos="left", r=1.8, gap=5)
