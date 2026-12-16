"""D2, Chapter 11, fig:acf-surjections. The relative error of the pole approximation of the Fubini numbers.

The method: the program computes the numbers a_n of ordered set partitions of [n] exactly by
a_n = sum_(k=1..n) binom(n, k) a_(n-k), and the approximation n!/(2 (log 2)^(n+1)) with 60 digits, and plots
log10 of the absolute relative error for n = 1 to 20, filled points for a positive error and hollow points for a
negative one. It checks the sign pattern +, +, -, - (the signs of n = 1 to 4), that rounding the approximation gives
a_n exactly for n <= 16 and not for n = 17, and that a fitted slope of the points is about log10(0.1097) = -0.96,
the ratio |log 2|/|log 2 + 2 pi i|.
"""

import math
from decimal import Decimal, getcontext
from math import comb, factorial

from mhb.figlib import WIDE, figure, style

getcontext().prec = 60
N = 20
A = [1]
for n in range(1, N + 1):
    A.append(sum(comb(n, k) * A[n - k] for k in range(1, n + 1)))
assert A[:6] == [1, 1, 3, 13, 75, 541]
L2 = Decimal(2).ln()
APPROX = [Decimal(factorial(n)) / (2 * L2 ** (n + 1)) for n in range(N + 1)]
REL = [float(APPROX[n] / A[n] - 1) for n in range(N + 1)]
assert [r > 0 for r in REL[1:5]] == [True, True, False, False]
assert all(int(APPROX[n].to_integral_value()) == A[n] for n in range(1, 17))
assert int(APPROX[17].to_integral_value()) != A[17]
Q = math.log(2) / abs(complex(math.log(2), 2 * math.pi))
assert round(Q, 4) == 0.1097
PTS = [(n, math.log10(abs(REL[n]))) for n in range(1, N + 1)]
mx = sum(x for x, _ in PTS) / N
my = sum(y for _, y in PTS) / N
SLOPE = sum((x - mx) * (y - my) for x, y in PTS) / sum((x - mx) ** 2 for x, _ in PTS)
assert abs(SLOPE - math.log10(Q)) < 0.05
# the line of the predicted slope through the upper part of the points
TOP = max(y - math.log10(Q) * x for x, y in PTS)

ALT = ("A chart with n from 1 to 20 across and log base 10 of the relative error up the side, from -22 to 0. The "
       "points go down along a straight line, from about -1.4 at n = 1 to about -20 at n = 20. A coloured line of "
       "slope -0.96 runs along the top of the points. Filled points mark a positive error and hollow points a "
       "negative one; they come in runs of about two.")


@figure("d2-acf-surjections", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def surj(c):
    c.axes(0, N + 1, -22, 0, xlabel="n", ylabel=r"\log_{10}\lvert\text{error}\rvert", xticks=[1, 5, 10, 15, 20],
           yticks=[-20, -15, -10, -5, 0], origin=(0, -22))
    c.segment((0.5, TOP + math.log10(Q) * 0.5), (N + 0.5, TOP + math.log10(Q) * (N + 0.5)), color="series1",
              width=style.VECTOR)
    for n, y in PTS:
        c.point((n, y), color="ink", r=1.8, hollow=REL[n] < 0)
    c.text((14, TOP + math.log10(Q) * 14), "slope $-0.96$", pos="above right", size="footnotesize",
           color="series1")
