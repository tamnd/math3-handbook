"""D9, Chapter 7, fig:kkln-bits. The influences of f = Maj(x_1, x_2, Tribes_{3,5}(x_3, ..., x_17)) in decreasing
order on a logarithmic axis, with the cut tau of the proof of thm:kkln-friedgut for eps = 1/4.

The program computes the influences by flipping each bit at each of the 2^17 points and checks them against the
exact values 1/2 and 2401/32768. Then it checks I[f] = 2.0991, k = 8, tau = 2.97e-9 below all influences, so that
J has all 17 bits, and the distance 0.2435 of the best function of x_1 and x_2.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

N = 17


def tribes(y):
    return -1 if any((y >> (3 * t)) & 7 == 7 for t in range(5)) else 1


TR = [tribes(y) for y in range(1 << 15)]
F = []
for x in range(1 << N):
    a, b, t = 1 - 2 * (x & 1), 1 - 2 * (x >> 1 & 1), TR[x >> 2]
    F.append(1 if a + b + t > 0 else -1)
CNT = [sum(1 for x in range(1 << N) if F[x] != F[x ^ (1 << i)]) for i in range(N)]
INF = [Fraction(c, 1 << N) for c in CNT]
assert INF[0] == INF[1] == Fraction(1, 2) and all(v == Fraction(2401, 32768) for v in INF[2:])
TOT = float(sum(INF))
assert abs(TOT - 2.0991) < 5e-5
EPS = 0.25
K = math.ceil(TOT / EPS) - 1
assert K == 8
TAU = EPS ** 2 * 9.0 ** (1 - K) / TOT ** 2
assert abs(TAU / 1e-9 - 2.97) < 5e-3 and TAU < min(INF)
# the best function of x_1 and x_2: wrong points when x_1 != x_2 and Tribes is -1, with g = 1 there
best = {}
for x in range(1 << N):
    best.setdefault(x & 3, 0)
    best[x & 3] += F[x]
WRONG = sum(1 for x in range(1 << N) if (1 if best[x & 3] >= 0 else -1) != F[x])
assert abs(WRONG / (1 << N) - 0.2435) < 5e-5 and WRONG / (1 << N) <= EPS

LOG = [math.log10(v) for v in INF]
LT = math.log10(TAU)
ALT = ("Seventeen dots over the ranks 1 to 17 on a logarithmic vertical axis from 10 to the minus 10 up to 1. "
       "Two dots sit at one half and fifteen dots at about 0.073. A dashed horizontal line near 3 times 10 to the "
       "minus 9 marks the cut tau of the proof, far below all the dots.")


@figure("d9-kkln-bits", size=(3.8, 2.4), aspect="auto", alt=ALT)
def bits(c):
    c.axes(0, 18, -10, 0.5, xlabel=r"\text{rank}", ylabel=r"\operatorname{Inf}_i", xticks=[1, 5, 10, 15, 17],
           yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.6, origin=(0, -10))
    c.curve([(0, LT), (18, LT)], color="series2", width=style.CURVE, dash="dashed")
    c.label((9, LT), r"\tau \approx 2.97 \cdot 10^{-9}", pos="above", size="footnotesize", halo=True)
    for i, y in enumerate(LOG):
        c.point((i + 1, y), color="series1", r=2.2)
    c.label((2, LOG[0]), r"x_1, x_2", pos="above right", size="footnotesize", halo=True)
    c.label((10, LOG[2]), r"x_3, \dots, x_{17}", pos="below", size="footnotesize", halo=True)
