"""T1, Chapter 7, fig:cfr-error. The error of the convergents of pi against 1/q_n^2, on a log scale.

The program expands a 50-digit value of pi, forms the convergents p_n/q_n for n = 0, ..., 12 and checks the bounds
1/(q_n (q_n + q_{n+1})) < |pi - p_n/q_n| < 1/(q_n q_{n+1}) <= 1/q_n^2 with exact fractions.
"""

import math
from decimal import Decimal
from fractions import Fraction

from mhb.figlib import FULL, figure

X = Fraction(Decimal("3.14159265358979323846264338327950288419716939937510"))


def expand(x, n):
    out = []
    for _ in range(n):
        a = math.floor(x)
        out.append(a)
        x = 1 / (x - a)
    return out


A = expand(X, 16)
assert A[:15] == [3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1]
P, Q = [1, A[0]], [0, 1]
for a in A[1:]:
    P.append(a * P[-1] + P[-2])
    Q.append(a * Q[-1] + Q[-2])
P, Q = P[1:], Q[1:]
N = 13
ERR = [abs(X - Fraction(P[n], Q[n])) for n in range(N)]
for n in range(N):
    assert Fraction(1, Q[n] * (Q[n] + Q[n + 1])) < ERR[n] < Fraction(1, Q[n] * Q[n + 1]) <= Fraction(1, Q[n] ** 2)
LE = [math.log10(e) for e in ERR]
LQ = [-2 * math.log10(Q[n]) for n in range(N)]

ALT = ("A plot over n from 0 to 12. Orange dots show the base-10 logarithm of the error |pi - p_n/q_n|, falling "
       "from about -0.8 to about -16; blue dots show the logarithm of 1/q_n squared, always above the orange "
       "dots. The gap is widest at n = 3, the convergent 355/113, where the next partial quotient is 292.")


@figure("t1-cfr-error", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 12.6, -17, 0, xlabel="n", ylabel="", xticks=list(range(0, 13, 2)),
           yticks=[-15, -10, -5, 0], yticklabels=["10^{-15}", "10^{-10}", "10^{-5}", "1"], origin=(0, -17), over=0.3,
           zero="")
    c.path([(n, LQ[n]) for n in range(N)], color="series1", width=0.5, dash="dashed")
    c.path([(n, LE[n]) for n in range(N)], color="series2", width=0.5)
    for n in range(N):
        c.point((n, LQ[n]), color="series1", r=1.4)
        c.point((n, LE[n]), color="series2", r=1.4)
    c.label((3, LE[3]), r"\tfrac{355}{113}", pos="below", size="scriptsize", color="series2")
    c.label((12, LQ[12]), r"1/q_n^2", pos="above", size="scriptsize", color="series1")
    c.label((12, LE[12]), r"|\pi - p_n/q_n|", pos="below left", size="scriptsize", color="series2")
