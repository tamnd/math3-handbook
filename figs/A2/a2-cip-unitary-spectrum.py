"""A2, Chapter 8, fig:cip-unitary-spectrum. The eigenvalues of unitary matrices lie on the unit circle.

Panel (a): the ten eigenvalues of a random unitary matrix of order 10, made by the QR factorization of a matrix with
independent complex normal entries (seed 7), with the phases of the diagonal of R moved into Q. Panel (b): the
eigenvalues of the Fourier matrix U of order 8 of Section 8.7, with U_jk = w^(jk)/sqrt(8) and w = exp(2 pi i/8).
Since U^4 = I they are fourth roots of unity: 1 three times, -1 twice, i twice and -i once. The method: the program
checks Q^*Q = I, that every eigenvalue has modulus 1, U^4 = I, and the multiplicities.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

rng = np.random.default_rng(7)
Z = rng.standard_normal((10, 10)) + 1j * rng.standard_normal((10, 10))
Q, R = np.linalg.qr(Z)
Q = Q * (np.diag(R) / abs(np.diag(R)))
assert np.allclose(Q.conj().T @ Q, np.eye(10))
ev = np.linalg.eigvals(Q)
assert np.allclose(abs(ev), 1)

N = 8
J = np.arange(N)
F = np.exp(2j * np.pi * np.outer(J, J) / N) / np.sqrt(N)
assert np.allclose(np.linalg.matrix_power(F, 4), np.eye(N))
fev = np.linalg.eigvals(F)
MULT = {1: 3, -1: 2, 1j: 2, -1j: 1}
for lam, m in MULT.items():
    assert sum(abs(fev - lam) < 1e-8) == m

ALT = ("Two unit circles in the complex plane. Left: ten coloured dots spread around the circle. Right: dots at "
       "1, i, -1 and -i only, with the counts 3, 2, 2 and 1 written next to them.")


def circle_axes(cv):
    cv.view(-1.55, 1.55, -1.45, 1.45)
    cv.axes(-1.3, 1.3, -1.3, 1.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(),
            yticks=(), zero="", over=0.15)
    cv.circle((0, 0), 1.0, color="muted", width=style.CTRL)


@figure("a2-cip-unitary-spectrum", size=(FULL, 2.4), panels=2, alt=ALT)
def unitary_spectrum(a, b):
    circle_axes(a)
    for z in ev:
        a.point((z.real, z.imag), color="accent", r=2.0)
    a.caption = "a random unitary matrix of order 10"
    circle_axes(b)
    for lam, m in MULT.items():
        z = complex(lam)
        b.point((z.real, z.imag), color="accent", r=2.4)
        b.label((z.real, z.imag), rf"\times {m}", pos=np.degrees(np.angle(z)) + 45, size="footnotesize",
                color="accent")
    b.caption = "the Fourier matrix of order 8"
