"""C6, Chapter 9, fig:sprs-comb. The comb with 8 teeth in C^64 and its coefficients in the Fourier basis.

y(n) = 1/sqrt 8 at the multiples of 8, and 0 elsewhere. The coefficients are the products with e^(2 pi i kn/64)/8. The
program checks that they are the same comb, and that 8 * 8 = 64.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 64
Y = np.where(np.arange(N) % 8 == 0, 1 / 8 ** 0.5, 0.0)
H = np.fft.fft(Y) / N ** 0.5
assert np.allclose(H, Y) and np.count_nonzero(Y) == 8 and abs(np.linalg.norm(Y) - 1) < 1e-12

ALT = ("Two panels with the same picture: 8 teeth of height 0.354 at 0, 8, 16, and so on to 56, and zeros between them. "
       "Left the comb y, right its coefficients in the Fourier basis.")


@figure("c6-sprs-comb", size=(FULL * 0.95, 1.55), panels=2, share=True, aspect="auto", alt=ALT)
def comb(left, right):
    for a, v, x, name in ((left, Y, "n", r"y_n"), (right, H.real, "k", r"\alpha_k")):
        a.axes(0, 64, 0, 21, xlabel=x, ylabel=name, xticks=[16, 32, 48, 64], yticks=[50 / 8 ** 0.5],
               yticklabels=["0.354"], over=2.5)
        for n in range(N):
            if v[n] > 1e-9:
                a.segment((n, 0), (n, 50 * float(v[n])), color="accent", width=0.9)
                a.point((n, 50 * float(v[n])), color="accent", r=1.4)
            else:
                a.point((n, 0), color="muted", r=0.6)
