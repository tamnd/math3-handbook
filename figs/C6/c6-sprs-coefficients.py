"""C6, Chapter 9, fig:sprs-coefficients. A signal, and the sizes of its coefficients in three bases, in falling order.

The signal has 256 samples of f(t) = 6t on [0, 0.4), -2 on [0.4, 0.7) and 3 on [0.7, 1), at the points (i + 1/2)/256.
The bases of R^256 or C^256 are the samples, the Fourier basis and the Haar basis, all orthonormal. The program checks
the share of the norm that is lost when the 20 largest coefficients are kept: 0.9216, 0.1959 and 0.0287.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 256
T = (np.arange(N) + 0.5) / N
F = np.where(T < 0.4, 6 * T, np.where(T < 0.7, -2.0, 3.0))


def haar(y):
    c, n = y.copy(), len(y)
    while n > 1:
        a, b = c[0:n:2].copy(), c[1:n:2].copy()
        c[:n // 2], c[n // 2:n] = (a + b) / 2 ** 0.5, (a - b) / 2 ** 0.5
        n //= 2
    return c


SIZES = [np.sort(np.abs(c))[::-1] for c in (F, np.fft.fft(F) / N ** 0.5, haar(F))]
NORM = np.linalg.norm(F)
assert all(abs(np.linalg.norm(s) - NORM) < 1e-9 for s in SIZES)
assert [round(float(np.linalg.norm(s[20:]) / NORM), 4) for s in SIZES] == [0.9216, 0.1959, 0.0287]
assert round(float(SIZES[1][59]), 2) == 0.56 and round(float(SIZES[2][37]), 2) == 0.05

ALT = ("Two panels. Left: a signal on [0, 1] that rises from 0 to 2.4, falls to -2 at 0.4 and jumps to 3 at 0.7. Right: "
       "the sizes of its 60 largest coefficients on a logarithmic scale. The samples stay near 3, the Fourier "
       "coefficients fall slowly to 0.56, and the Haar coefficients fall in steps to 0.05 after 37 terms.")


@figure("c6-sprs-coefficients", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1, 1.35), alt=ALT)
def coefficients(left, right):
    left.axes(0, 1, -2.4, 3.6, xlabel="t", ylabel="f", xticks=[0.4, 0.7], yticks=[-2, 3], over=0.12)
    for a, b in ((0, 0.4), (0.4, 0.7), (0.7, 1)):
        k = (T >= a) & (T < b)
        left.curve(list(zip(T[k], F[k])), color="ink")
    right.axes(0, 60, -20, 16, xlabel="j", ylabel="", xticks=[20, 40, 60], yticks=[-20, -10, 0, 10],
               yticklabels=["10^{-2}", "10^{-1}", "1", "10"], over=2, origin=(0, -20))
    for s, colour, dash, word, at in zip(SIZES, ("series1", "series2", "series3"), ("solid", "dashed", "dotted"),
                                         ("samples", "Fourier", "Haar"), ((46, 7), (46, 0.7), (27, -13))):
        right.polyline([(j + 1, 10 * float(np.log10(s[j]))) for j in range(60)], color=colour, dash=dash, width=1.2)
        right.text(at, word, pos="right", size="scriptsize", color=colour, gap=0)
