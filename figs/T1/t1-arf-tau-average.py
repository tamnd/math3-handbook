"""T1, Chapter 5, fig:arf-tau-average. The error in D(x) = tau(1) + ... + tau(x) after the main term x log x.

The plot shows (D(x) - x log x)/x for the integers x from 1 to 1000. The proof in the text shows this lies between -1
and 1; in fact it lies between 0.13 and 1 and settles near 2 gamma - 1 = 0.1544..., drawn dashed (gamma is Euler's
constant), as Dirichlet proved in 1849. The program computes D with a divisor sieve and checks the range and the
second-term bound |D(x) - x log x - (2 gamma - 1) x| < sqrt x on the plotted range.
"""

import math

from mhb.figlib import FULL, figure

N = 1000
G = 0.5772156649015329
TAU = [0] * (N + 1)
for d in range(1, N + 1):
    for k in range(d, N + 1, d):
        TAU[k] += 1
D = [0]
for x in range(1, N + 1):
    D.append(D[-1] + TAU[x])
R = [(D[x] - x * math.log(x)) / x for x in range(1, N + 1)]
assert 0.13 < min(R) and max(R) == 1.0 and max(R[99:]) < 0.26
for x in range(1, N + 1):
    assert abs(D[x] - x * math.log(x) - (2 * G - 1) * x) < math.sqrt(x)
assert D[10] == 27 and D[30] == 111 and D[100] == 482 and D[1000] == 7069

ALT = ("The quantity (D(x) minus x log x) divided by x for x from 1 to 1000. It starts at 1, drops fast, and from "
       "about x = 100 on it wobbles in a narrowing band around the dashed line at height 2 gamma minus 1, about "
       "0.154.")


@figure("t1-arf-tau-average", size=(FULL * 0.8, 1.9), alt=ALT, aspect="auto")
def avg(c):
    c.axes(0, N + 20, 0, 1.05, xlabel="x", ylabel="", xticks=[1, 250, 500, 750, 1000], yticks=[0.5, 1],
           over=0.08)
    c.path([(x, R[x - 1]) for x in range(1, N + 1)], color="series2", width=0.6)
    c.segment((0, 2 * G - 1), (N, 2 * G - 1), color="series1", width=0.6, dash="dashed")
    c.label((N, 2 * G - 1), r"2\gamma - 1", pos="above left", size="scriptsize", color="series1")
    c.label((60, 0.62), r"(D(x) - x \log x)/x", pos="right", size="scriptsize", color="series2")
