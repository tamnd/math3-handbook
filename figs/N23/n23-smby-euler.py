"""N23, Chapter 3, fig:smby-euler. The errors for ln 2 = 1 - 1/2 + 1/3 - ... with n terms, on a logarithmic scale.

The Euler transform is E_n = sum over j < n of 2^(-j-1) (Delta^j c)_0 with (Delta c)_k = c_k - c_(k+1); for c_k = 1/(k + 1)
the difference (Delta^j c)_0 is 1/(j + 1). The program works with fractions, checks this formula with the table of
differences, and checks the bound 2^(-n) for the error and the value E_11 of the section.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

M = 25
LN2 = sum(Fraction(1, j * 2**j) for j in range(1, 200))
assert abs(float(LN2) - math.log(2)) < 1e-15
C = [Fraction(1, k + 1) for k in range(M)]
FIRST, row = [], C
while row:
    FIRST.append(row[0])
    row = [p - q for p, q in zip(row, row[1:])]
assert FIRST == C

PARTIAL = [abs(sum((-1) ** k * C[k] for k in range(n)) - LN2) for n in range(1, M + 1)]
EULER = [abs(sum(FIRST[j] / 2 ** (j + 1) for j in range(n)) - LN2) for n in range(1, M + 1)]
assert all(e <= Fraction(1, 2**n) for n, e in enumerate(EULER, 1))
assert abs(float(EULER[10]) / 3.79e-5 - 1) < 0.01
assert all(Fraction(1, 2 * n + 2) < e < Fraction(1, 2 * n) for n, e in enumerate(PARTIAL, 1))

ALT = ("Errors on a logarithmic scale for n from 1 to 25. The circles of the partial sums stay near the top and fall slowly "
       "from about 0.3 to 0.02. The dots of the Euler transform fall nearly on a straight line to about 10^-9, a little "
       "below a dashed line.")


@figure("n23-smby-euler", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def euler(c):
    c.axes(0, 25.6, -9.4, 0.3, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20, 25], yticks=[-9, -6, -3, 0],
           yticklabels=["10^{-9}", "10^{-6}", "10^{-3}", "1"], over=0.25, zero="", origin=(0, -9.4))
    c.segment((1, math.log10(0.5)), (25, -25 * math.log10(2)), color="muted", width=0.9, dash="dashed")
    c.points([(n, math.log10(e)) for n, e in enumerate(PARTIAL, 1)], color="series2", hollow=True, r=1.7)
    c.points([(n, math.log10(e)) for n, e in enumerate(EULER, 1)], color="series1", r=1.5)
