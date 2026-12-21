"""A8, Chapter 2, fig:msk-dft. The Fourier matrix of C_8 as a grid of phases.

The entry in row j and column k is U_{jk} = w^{jk}/sqrt(8) with w = e^{2 pi i/8}, as in A2. The program checks that U
is unitary, and that its columns f_k are eigenvectors of the cyclic shift S e_j = e_{j+1}, with S f_k = w^{-k} f_k,
so that U^{-1} S U is diagonal: the regular representation of C_8 splits into eight lines.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 8
W = cmath.exp(2j * math.pi / N)
U = [[W ** (j * k) / math.sqrt(N) for k in range(N)] for j in range(N)]
for a in range(N):
    for b in range(N):
        s = sum(U[m][a].conjugate() * U[m][b] for m in range(N))
        assert abs(s - (1 if a == b else 0)) < 1e-12
for k in range(N):
    f = [U[j][k] for j in range(N)]
    shifted = [f[(j - 1) % N] for j in range(N)]
    assert all(abs(shifted[j] - W ** (-k) * f[j]) < 1e-12 for j in range(N))

ALT = ("An 8 by 8 grid. In row j and column k, for j and k from 0 to 7, a small circle holds a hand that points at the "
       "angle 2 pi j k over 8, the phase of omega to the power j k. Row 0 and column 0 point right everywhere; row 4 "
       "alternates right and left; row 1 turns one eighth further at each step. Beside it: U j k = omega to the jk over "
       "the root of 8, and U star U = I.")


@figure("a8-msk-dft", size=(FULL, 2.2), alt=ALT)
def dft(c):
    h = 0.62
    for j in range(N):
        c.label((-0.35, -(j + 0.5) * h), str(j), pos="center", color="muted", size="scriptsize")
        c.label(((j + 0.5) * h, 0.3), str(j), pos="center", color="muted", size="scriptsize")
        for k in range(N):
            x, y = (k + 0.5) * h, -(j + 0.5) * h
            c.circle((x, y), 0.24, color="light", width=0.5)
            t = 2 * math.pi * ((j * k) % N) / N
            c.segment((x, y), (x + 0.22 * math.cos(t), y + 0.22 * math.sin(t)), color="series1", width=1.1)
    c.label((-0.8, -N * h / 2), "j", pos="center", color="muted", size="footnotesize")
    c.label((N * h / 2, 0.75), "k", pos="center", color="muted", size="footnotesize")
    c.label((N * h + 0.6, -1.4), r"U_{jk} = \frac{\omega^{jk}}{\sqrt{8}}, \quad \omega = e^{2\pi i/8}", pos="right",
            size="footnotesize")
    c.label((N * h + 0.6, -2.6), r"U^{*}U = I", pos="right", size="footnotesize")
    c.label((N * h + 0.6, -3.6), r"Sf_k = \omega^{-k}f_k", pos="right", size="footnotesize")
