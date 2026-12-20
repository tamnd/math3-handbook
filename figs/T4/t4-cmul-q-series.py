"""T4, Chapter 10, fig:cmul-q-series.

The partial sums S_n = 1/q + 744 + c_1 q + ... + c_n q^n of the q-expansion of j at tau = (1 + sqrt(-163))/2,
where q = -e^(-pi sqrt(163)), with S_(-1) = 1/q. The plot shows log10 |S_n - j(tau)| for n = -1, 0, ..., 5,
with j(tau) = -640320^3. The error is about 744 for S_(-1) and 7.5e-13 for S_0, and then falls by 15 or more
orders of magnitude with each term.

The method: the program computes q in decimal arithmetic at 160 digits (pi by Machin's formula), forms the
partial sums with c_1, ..., c_5 = 196884, 21493760, 864299970, 20245856256, 333202640600, and checks the
caption. The error of S_5 is about c_6 |q|^6 with c_6 = 4252023300096, which the program checks as well.
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure

getcontext().prec = 160


def arctan_inv(n):
    """arctan(1/n) by its series."""
    s, k, t = Decimal(0), 0, Decimal(1) / n
    while t != 0:
        s += t / (2 * k + 1) if k % 2 == 0 else -t / (2 * k + 1)
        t /= n * n
        k += 1
    return s


PI = 16 * arctan_inv(5) - 4 * arctan_inv(239)
assert str(PI).startswith("3.14159265358979323846264338327950288419716939937510")
Q = -(-PI * Decimal(163).sqrt()).exp()
J = Decimal(-640320 ** 3)
C = [744, 196884, 21493760, 864299970, 20245856256, 333202640600]
S = [1 / Q]
for n, cn in enumerate(C):
    S.append(S[-1] + cn * Q ** n)
ERR = [abs(s - J) for s in S]
assert abs(ERR[0] - 744) < Decimal("1e-11")
assert abs(float(ERR[1]) / 7.5e-13 - 1) < 0.01
LOG = [float(e.log10()) for e in ERR]
assert all(LOG[k] - LOG[k + 1] >= 15 for k in range(1, 6))
assert abs(float(ERR[6]) / (4252023300096 * float(abs(Q)) ** 6) - 1) < 1e-10

ALT = ("Seven dots joined by a line, the base 10 logarithm of the error of the partial sums S_n for n = -1 to 5. "
       "The first dot is near 10^3; the second drops to about 10^-12; each later dot is 15 or more steps lower, "
       "ending below 10^-90.")


@figure("t4-cmul-q-series", size=(FULL, 2.6), aspect="auto", alt=ALT)
def q_series(c):
    pts = list(zip(range(-1, 6), LOG))
    c.view(-2.0, 6.0, -102, 12)
    c.axes(-1.5, 5.5, -100, 5, xlabel="n", ylabel="", xticks=(-1, 0, 1, 2, 3, 4, 5),
           yticks=(0, -25, -50, -75, -100),
           yticklabels=("10^{0}", "10^{-25}", "10^{-50}", "10^{-75}", "10^{-100}"), origin=(-1.5, -100),
           zero="", over=0.3)
    c.path(pts, color="series1")
    for p in pts:
        c.point(p, color="series1")
    c.label(pts[0], "744", pos="above right", size="small")
    c.label(pts[1], r"7.5 \cdot 10^{-13}", pos="above right", size="small")
