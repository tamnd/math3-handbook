"""N24, Chapter 3, fig:hske-picard. Coefficients of exact data and of data with errors, against the singular values.

The kernel is exp(-(x - y)^2) on [0, 1]^2, and g = Gf with f(y) = y. The coefficients of the data with errors come from
the test TestPicard of the package examples/N24/schmidt, which adds random numbers up to 10^(-6) at 30 Gauss nodes. The
program computes the singular values and the exact coefficients again.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 9
NOISY = (0.43158, 0.036371, 0.00026614, 6.3644e-6, 1.1942e-7, 1.3892e-7, 6.5127e-8, 7.2033e-9, 6.7595e-8)
_x, _w = np.polynomial.legendre.leggauss(30)
_x, _w = (_x + 1) / 2, _w / 2
_r = np.sqrt(_w)
_u, _s, _ = np.linalg.svd(_r[:, None] * np.exp(-(_x[:, None] - _x[None, :]) ** 2) * _r[None, :])
S = _s[:N]
_g = [x * math.sqrt(math.pi) / 2 * (math.erf(x) + math.erf(1 - x)) + (math.exp(-x * x) - math.exp(-(1 - x) ** 2)) / 2
      for x in _x]
EXACT = np.abs(_u.T @ (_r * np.array(_g)))[:7]
assert np.allclose(S[:6], [0.86484, 0.12622, 0.0085586, 0.00036901, 1.174e-5, 2.9675e-7], rtol=1e-3)
assert np.allclose(EXACT[:6], [0.43158, 0.036371, 0.00026608, 6.3653e-6, 1.198e-8, 1.6007e-10], rtol=1e-3)
assert all(NOISY[n] < S[n] for n in range(6)) and all(NOISY[n] > S[n] for n in range(6, N))

ALT = ("Three sequences for n from 1 to 9 on a logarithmic scale. The line of the singular values falls from 0.9 to about "
       "10 to the power -12. The coefficients of the exact data fall faster, to about 10 to the power -13 at n = 7. The "
       "coefficients of the data with errors agree with them up to n = 4. Then they stay between 10 to the powers -9 and "
       "-6, and from n = 7 on they are above the line of the singular values.")


@figure("n24-hske-picard", size=(FULL * 0.8, 2.7), aspect="auto", alt=ALT)
def picard(c):
    c.axes(0, N + 0.3, -14, 0, xlabel="n", ylabel="", xticks=list(range(1, N + 1)), yticks=[-12, -9, -6, -3, 0],
           yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"], over=0.5, zero="", origin=(0, -14))
    lg = [[(n + 1, math.log10(v)) for n, v in enumerate(s)] for s in (S, EXACT, NOISY)]
    c.polyline(lg[0], color="ink", width=1.2)
    c.polyline(lg[1], color="series1", width=0.5)
    c.points(lg[1], color="series1", r=2.6, hollow=True)
    c.points(lg[2], color="series2", r=1.5)
    c.label((3, lg[0][2][1]), "s_n", pos="above right", size="footnotesize", gap=3)
    c.text((6, lg[1][5][1]), "exact data", pos="below left", size="scriptsize", color="series1", gap=5)
    c.text((7.5, -6.6), "data with errors", pos="above", size="scriptsize", color="series2", gap=5)
