"""P3, Chapter 5, fig:wconv-helly. Distribution functions with no limit, and a subsequence that converges.

The laws N(m_n, 1) with m_n = 2 sin n have the distribution functions F_n(x) = Phi(x - m_n). Panel (a) draws F_n
for n = 1, ..., 10: the centres m_n wander in [-2, 2] and the sequence does not converge. Panel (b) draws a
subsequence n_1 < n_2 < ... chosen so that each m_{n_k} is closer to 2 than half the distance of the one before,
with the limit Phi(x - 2) dashed. The program checks that the chosen m_{n_k} increase to 2.
"""

import math

from mhb.figlib import FULL, figure


def F(m):
    return lambda x: 0.5 * math.erfc(-(x - m) / math.sqrt(2))


SUB, n = [1], 1
while len(SUB) < 5:
    n += 1
    if 2 - 2 * math.sin(n) < (2 - 2 * math.sin(SUB[-1])) / 2:
        SUB.append(n)
MS = [2 * math.sin(k) for k in SUB]
assert all(a < b for a, b in zip(MS, MS[1:])) and 2 - MS[-1] < 0.01

ALT = ("Two panels of S-shaped curves over -5 to 5. (a) Ten curves whose centres are scattered between -2 and 2. "
       "(b) Five curves of a subsequence that crowd onto a dashed curve centred at 2.")


@figure("p3-wconv-helly", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def helly(a, b):
    for cv in (a, b):
        cv.axes(-5, 5, 0, 1, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1], origin=(-5, 0),
                over=0.5)
    for k in range(1, 11):
        a.function(F(2 * math.sin(k)), -5, 5, n=200, color="series1", width=0.5)
    a.caption = r"$F_n$ for $n = 1, \ldots, 10$"
    for m in MS:
        b.function(F(m), -5, 5, n=200, color="series1", width=0.5)
    b.function(F(2), -5, 5, n=200, color="series2", width=0.9, dash="dashed")
    b.caption = r"$n_k = " + ", ".join(str(k) for k in SUB) + r"$"
