"""C1, Chapter 4, fig:bap-coefficients. The Chebyshev coefficients |a_k| of three functions against k.

The coefficients come from the interpolant at 257 Chebyshev points (one FFT), close enough to the series for
k <= 60. The program checks:
- for e^x, a_k = 2 I_k(1), which falls faster than any rho^-k and is below 10^-15 from k = 15 on;
- for Runge's function 1/(1 + 25x^2), the even |a_k| follow rho^-k with rho = 1.2198 of the Bernstein ellipse
  through +-i/5 (the ratio |a_k| rho^k stays within a factor 1.1 of its value at k = 40, for 20 <= k <= 60);
- for |x|, the even coefficients are (4/pi)/(k^2 - 1) up to sign, a decay of order k^-2 only (an exercise of the chapter).
The odd coefficients of the two even functions are zero and are not drawn.
"""

import math

import numpy as np

from _bap import cheb_coeffs
from _c1 import logaxes
from mhb.figlib import FULL, figure, style

N = 256
K = np.arange(61)
AE = np.abs(cheb_coeffs(np.exp, N))[:61]
AR = np.abs(cheb_coeffs(lambda x: 1 / (1 + 25 * x * x), N))[:61]
AA = np.abs(cheb_coeffs(np.abs, 4096))[:61]
RHO = 0.2 + math.sqrt(1.04)
I1 = [sum((0.5) ** (2 * m + k) / (math.factorial(m) * math.factorial(m + k)) for m in range(30)) for k in range(12)]
assert np.allclose(AE[:12], [2 * v if k else v for k, v in enumerate(I1)], rtol=1e-12, atol=1e-16)
assert all(AE[k] < 1e-15 for k in range(15, 61))
r40 = AR[40] * RHO ** 40
assert all(1 / 1.1 < AR[k] * RHO ** k / r40 < 1.1 for k in range(20, 61, 2))
assert all(abs(AA[k] - 4 / math.pi / (k * k - 1)) < 1e-5 for k in range(2, 61, 2))
EVEN = [k for k in K if k % 2 == 0]

ALT = ("A plot of the size of the Chebyshev coefficients against k from 0 to 60, on a scale of powers of ten from "
       "10^-16 to 1. The black dots of e^x fall faster and faster and reach about 5 times 10^-17 at k = 15; the "
       "coefficients after that are rounding noise and are not drawn. The accent dots of Runge's function fall along "
       "a straight dashed line of slope rho^-k with rho = 1.22, to about 10^-6 at k = 60. The hollow dots of |x| "
       "fall slowly, like 1/k^2, to about 3 times 10^-4.")


@figure("c1-bap-coefficients", size=(FULL, 2.2), aspect="auto", alt=ALT)
def coefficients(c):
    logaxes(c, 0, 60, -17, 0.5, xlabel="k", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[-16, -12, -8, -4, 0],
            xlog=False, xticklabels=["0", "10", "20", "30", "40", "50", "60"], over=1.4)
    c.polyline([(0, math.log10(r40)), (60, math.log10(r40) - 60 * math.log10(RHO))], color="muted",
               width=style.CONSTR, dash="dashed")
    for k in K:
        if k <= 15:
            c.point((int(k), math.log10(AE[k])), r=1.3)
    for k in EVEN:
        c.point((k, math.log10(AR[k])), r=1.3, color="accent")
        c.point((k, math.log10(AA[k])), r=1.3, hollow=True)
    c.label((60, math.log10(AR[60])), r"1/(1 + 25x^2)", pos="below left", size="footnotesize", color="accent", gap=5)
    c.label((60, math.log10(AA[60])), r"|x|", pos="above left", size="footnotesize", gap=4)
    c.label((12, math.log10(AE[12])), r"e^x", pos="right", size="footnotesize", gap=4)
