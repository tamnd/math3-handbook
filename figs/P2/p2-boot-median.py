"""P2, Chapter 9, fig:boot-median (03-boot-standard-error.md). The exact bootstrap law of the median of the sleep data.

The bootstrap median of ten values is the mean of the 5th and 6th smallest values of the resample. The program lists
all 92378 count vectors (m_1, ..., m_10) with sum 10, gives each the multinomial probability 10!/(m_1! ... m_10! 10^10),
and adds the probabilities of equal medians (exact integers, no simulation). The law has 35 atoms; the plot
leaves out the seven outside 0.4 to 2.8, whose masses are below 0.001. The program checks
the total 10^10, the atom 0.308 at 1.3 and the standard deviation 0.229 (the ideal bootstrap standard error).
"""

import math
from collections import Counter
from itertools import combinations

from mhb.figlib import FULL, figure, style

XS = sorted([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
N = 10
LAW = Counter()
for cut in combinations(range(2 * N - 1), N - 1):
    m, prev = [], -1
    for c in cut:
        m.append(c - prev - 1)
        prev = c
    m.append(2 * N - 2 - prev)
    w = math.factorial(N)
    for k in m:
        w //= math.factorial(k)
    vals = [v for v, k in zip(XS, m) for _ in range(k)]
    LAW[round((vals[4] + vals[5]) / 2, 2)] += w
TOT = N ** N
assert sum(LAW.values()) == TOT and len(LAW) == 35
P = {v: w / TOT for v, w in LAW.items()}
MEAN = sum(v * p for v, p in P.items())
SE = math.sqrt(sum(v * v * p for v, p in P.items()) - MEAN ** 2)
assert abs(P[1.3] - 0.308) < 0.001 and abs(SE - 0.229) < 0.001

ALT = ("A stem plot of the bootstrap law of the median of the sleep data, on a scale from 0.5 to 2.5. The stems "
       "crowd between 0.8 and 1.9. The tallest stem, about 0.31, is at 1.3; stems of about 0.13 stand at 1.25 and "
       "1.35. The other stems are short, and a few tiny ones reach 2.4.")


@figure("p2-boot-median", size=(FULL, 1.9), aspect="auto", alt=ALT)
def median(a):
    a.axes(0.4, 2.8, 0, 0.36, xlabel=r"\text{median}^*", ylabel=r"P^*", xticks=[0.5, 1, 1.5, 2, 2.5],
           yticks=[0.1, 0.2, 0.3], origin=(0.4, 0), zero="", over=0.04)
    for v, p in sorted(P.items()):
        if not 0.4 < v < 2.8:
            continue
        a.segment((v, 0), (v, p), color="accent", width=style.CURVE)
    a.label((1.3, P[1.3]), r"1.3", pos="right", size="scriptsize")
