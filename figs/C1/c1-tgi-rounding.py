"""C1, Chapter 5, fig:tgi-rounding. The rounding error of the FFT and of the direct sum against N.

For random complex vectors x of length N = 2^p the program measures the relative 2-norm error of a transform
followed by its inverse, ||x' - x||/||x||, in units of u = 2^-53: by the radix-2 FFT for p = 2, ..., 16 and by the
direct sum (with the exponents reduced mod N) for p = 2, ..., 12. It checks that the FFT error stays below
0.5 log2 N in units of u, and that the error of the direct sum grows at least 2.5 times from N = 2^8 to 2^12 while
the FFT error grows by less than 1.5 times.
"""

import math

import numpy as np

from _c1 import logaxes
from _tgi import dft, fft, ifft
from mhb.figlib import FULL, figure, style

U = 2.0 ** -53
RNG = np.random.default_rng(1)
FFT_E, DIR_E = {}, {}
for p in range(2, 17):
    n = 2 ** p
    x = RNG.standard_normal(n) + 1j * RNG.standard_normal(n)
    FFT_E[p] = float(np.linalg.norm(ifft(fft(x)) - x) / np.linalg.norm(x)) / U
    if p <= 12:
        y = np.conj(dft(np.conj(dft(x)))) / n
        DIR_E[p] = float(np.linalg.norm(y - x) / np.linalg.norm(x)) / U
assert all(FFT_E[p] < 0.5 * p for p in FFT_E)
assert DIR_E[12] / DIR_E[8] > 2.5 and FFT_E[12] / FFT_E[8] < 1.5

ALT = ("A plot of the measured error, in units of u, against N from 4 to 65536, both on scales of powers of ten. The "
       "accent dots of the FFT rise slowly from about 0.3 at N = 4 to about 4, like log N. The black dots of the "
       "direct sum rise from about 0.6 to 14 at N = 4096, along a line of slope near one half.")


@figure("c1-tgi-rounding", size=(FULL, 2.2), aspect="auto", alt=ALT)
def rounding(c):
    l2 = math.log10(2)
    logaxes(c, 2 * l2, 16 * l2, -0.5, 1.5, xlabel="N", xticks=[1, 2, 3, 4], yticks=[0, 1], over=0.05)
    for table, col in ((FFT_E, "accent"), (DIR_E, "ink")):
        pts = [(p * l2, math.log10(v)) for p, v in table.items()]
        c.polyline(pts, color=col, width=style.VECTOR)
        for q in pts:
            c.point(q, r=1.4, color=col)
    c.label((11 * l2, math.log10(DIR_E[11])), r"\text{direct sum}", pos="above left", size="footnotesize", gap=5)
    c.label((14 * l2, math.log10(FFT_E[14])), r"\text{FFT}", pos="below", size="footnotesize", color="accent", gap=4)
