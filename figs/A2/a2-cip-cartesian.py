"""A2, Chapter 8, fig:cip-cartesian. The Cartesian decomposition T = A + iB and the numerical range of T.

T = [[1 + i, 2], [0, 2 - i]], with Hermitian parts A = (T + T^*)/2 and B = (T - T^*)/(2i). The coloured region is the
numerical range W(T), the set of the numbers <v, Tv> for unit vectors v. For a 2 by 2 matrix it is a filled ellipse
with the eigenvalues 1 + i and 2 - i of T as foci. The real part of <v, Tv> is <v, Av> and the imaginary part is
<v, Bv>, so W(T) lies in the dashed box [a_1, a_2] x [b_1, b_2] made by the eigenvalues of A and of B, and it touches
all four sides. The method: the boundary point in the direction e^{i t} is <v, Tv> for a top eigenvector v of the
Hermitian part of e^{-it} T; the program checks that the sum of the distances to the two foci is constant on the
boundary, and that the extreme real and imaginary parts are the extreme eigenvalues of A and B.
"""

import numpy as np

from mhb.figlib import FILL, WIDE, figure, style, tint

T = np.array([[1 + 1j, 2], [0, 2 - 1j]])
H = lambda M: (M + M.conj().T) / 2
A, B = H(T), (T - T.conj().T) / 2j
assert np.allclose(A + 1j * B, T)
a1, a2 = np.linalg.eigvalsh(A)
b1, b2 = np.linalg.eigvalsh(B)
lam = np.linalg.eigvals(T)
bd = []
for t in np.linspace(0, 2 * np.pi, 361):
    w, V = np.linalg.eigh(H(np.exp(-1j * t) * T))
    v = V[:, -1]
    bd.append(np.vdot(v, T @ v))
bd = np.array(bd)
dist = abs(bd - lam[0]) + abs(bd - lam[1])
assert np.ptp(dist) < 1e-9
assert np.isclose(bd.real.min(), a1) and np.isclose(bd.real.max(), a2)
assert np.isclose(bd.imag.min(), b1) and np.isclose(bd.imag.max(), b2)

ALT = ("The complex plane with a coloured filled ellipse. Two dots inside it, the eigenvalues 1 + i and 2 - i, are "
       "its foci. A dashed rectangle surrounds the ellipse and touches it on all four sides; its sides are at the "
       "eigenvalues of A on the real axis and of B on the imaginary axis.")


@figure("a2-cip-cartesian", size=(WIDE, 2.9), alt=ALT)
def cartesian(cv):
    cv.axes(-0.3, 3.3, -2.0, 2.0, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(),
            yticks=(), zero="0")
    cv.path([(z.real, z.imag) for z in bd], closed=True, color=None, fill=tint("accent", 0.8), layer=FILL)
    cv.path([(z.real, z.imag) for z in bd], closed=True, color="accent", width=style.CURVE)
    box = [(a1, b1), (a2, b1), (a2, b2), (a1, b2)]
    cv.path(box, closed=True, color="ink", width=style.CTRL, dash="dashed")
    for z, name in zip(sorted(lam, key=lambda z: z.real), (r"\lambda_1", r"\lambda_2")):
        cv.point((z.real, z.imag), name, pos="above", r=1.8)
    cv.label((a1, b1), "a_1", pos="below", size="footnotesize")
    cv.label((a2, b1), "a_2", pos="below", size="footnotesize")
    cv.label((a2, b1), "b_1", pos="right", size="footnotesize")
    cv.label((a2, b2), "b_2", pos="right", size="footnotesize")
    cv.label((1.5, 0), "W(T)", pos="center", color="accent", halo=True)
