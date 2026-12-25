"""A2, Chapter 8, fig:cip-hermitian-spectrum. Self-adjoint matrices have real eigenvalues.

T is a random 6 by 6 complex matrix (seed 3, independent complex normal entries, divided by sqrt 6). Panel (a): the
eigenvalues of its Hermitian part A = (T + T^*)/2 lie on the real axis, and the eigenvalues of its skew-Hermitian part
(T - T^*)/2 = iB lie on the imaginary axis. Panel (b): the eigenvalues of T itself, which lie anywhere in the plane.
The method: the program checks that A and B are Hermitian, that T = A + iB, and that the eigenvalues of A are real
and those of iB are purely imaginary to within 1e-12.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

rng = np.random.default_rng(3)
n = 6
T = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(n)
A = (T + T.conj().T) / 2
B = (T - T.conj().T) / 2j
assert np.allclose(A, A.conj().T) and np.allclose(B, B.conj().T) and np.allclose(T, A + 1j * B)
ea = np.linalg.eigvals(A)
eb = np.linalg.eigvals(1j * B)
et = np.linalg.eigvals(T)
assert np.all(abs(ea.imag) < 1e-12) and np.all(abs(eb.real) < 1e-12)
M = 2.3
assert max(abs(np.concatenate([ea, eb, et]))) < M

ALT = ("Two complex planes. Left: six coloured dots on the real axis and six black rings on the imaginary axis. "
       "Right: six coloured dots scattered in the plane, five of them below the real axis and one almost on it.")


def plane(cv):
    cv.view(-M - 0.1, M + 0.45, -M - 0.1, M + 0.45)
    cv.axes(-M, M, -M, M, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, -1, 1, 2],
            yticks=[-2, -1, 1, 2], zero="", over=0.4)


@figure("a2-cip-hermitian-spectrum", size=(FULL, 2.5), panels=2, alt=ALT)
def hermitian_spectrum(a, b):
    plane(a)
    for z in ea:
        a.point((z.real, 0), color="accent", r=2.0)
    for z in eb:
        a.point((0, z.imag), color="ink", hollow=True, r=2.0)
    a.caption = "the parts $A$ (dots) and $iB$ (rings)"
    plane(b)
    for z in et:
        b.point((z.real, z.imag), color="accent", r=2.0)
    b.caption = "the matrix $T = A + iB$"
