"""N23, Chapter 5, fig:asxp-terms. The errors |s_N(0.1) - S(0.1)| for N = 1, ..., 25 on a logarithmic scale.

S(x) is the integral of e^(-t)/(1 + xt) over t > 0 and s_N the sum of the first N terms of 1 - x + 2! x^2 - 3! x^3 + ....
The program takes S(0.1) from the convergent expansion of the exponential integral, S(x) = e^(1/x) E_1(1/x)/x, with
fractions of 60 digits. It checks that the errors change their sign at each step, that each is at most N! 0.1^N, that the
least one is at N = 10 with the size 1.77e-4, and that the first omitted term is least at N = 9 and 10.
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure

getcontext().prec = 60
GAMMA = Decimal("0.577215664901532860606512090082402431042159335939923598805767")
Z = Decimal(10)
E1 = -GAMMA - Z.ln() + sum((-1) ** (k + 1) * Z**k / (k * math.factorial(k)) for k in range(1, 120))
S = Z * Z.exp() * E1
assert abs(S - Decimal("0.9156333394")) < Decimal("1e-10")

M = 25
ERR = {N: sum((-1) ** n * math.factorial(n) / Z**n for n in range(N)) - S for N in range(1, M + 1)}
assert all((ERR[N] > 0) == (N % 2 == 1) for N in ERR)
assert all(abs(ERR[N]) < math.factorial(N) / Z**N for N in ERR)
assert min(ERR, key=lambda N: abs(ERR[N])) == 10 and abs(float(ERR[10]) / -1.77e-4 - 1) < 2e-3
assert math.factorial(9) / Z**9 == math.factorial(10) / Z**10


def lg(v):
    return math.log10(abs(float(v)))


ALT = ("Dots for N from 1 to 25. The dots fall from about 0.08 at N = 1 to a flat lowest part near N = 10, with the size "
       "1.8 times 10^-4, and then rise faster and faster to about 0.4 at N = 25. Filled and hollow dots alternate, and "
       "the filled ones are at the odd N. A smooth curve runs a little above the dots with the same shape.")


@figure("n23-asxp-terms", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def terms(c):
    c.axes(0, 25.6, -4.2, 0.35, xlabel="N", ylabel="", xticks=[1, 5, 10, 15, 20, 25], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.2, zero="", origin=(0, -4.2))
    c.segment((10, -4.2), (10, lg(ERR[10])), color="muted", width=0.6, dash="dashed")
    c.polyline([(1 + i / 5, math.lgamma(2 + i / 5) / math.log(10) - 1 - i / 5) for i in range(5 * (M - 1) + 1)],
               color="series2", width=0.9)
    c.points([(N, lg(e)) for N, e in ERR.items() if e > 0], color="series1", r=1.7)
    c.points([(N, lg(e)) for N, e in ERR.items() if e < 0], color="series1", hollow=True, r=1.7)
