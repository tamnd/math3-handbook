"""T1, Chapter 10, fig:cheb-primorial. The logarithm of the product of the primes up to n.

The staircase is theta(n), the sum of log p over the primes p <= n, for n <= 1000. The bound of the text is
theta(n) < n log 4 (upper line). The dashed line y = n is the true size: the prime number theorem says
theta(n)/n tends to 1. The program checks theta(n) < n log 4 and theta(n) < n for n <= 1000, and that the largest
ratio theta(n)/n there is about 0.9698, at n = 887.
"""

import math

from mhb.figlib import FULL, figure

N = 1000
PRIMES = [p for p in range(2, N + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
TH = [0.0] * (N + 1)
for n in range(2, N + 1):
    TH[n] = TH[n - 1] + (math.log(n) if n in PRIMES else 0.0)
assert all(TH[n] < n * math.log(4) and TH[n] < n for n in range(1, N + 1))
TOP = max((TH[n] / n, n) for n in range(2, N + 1))
assert abs(TOP[0] - 0.9698) < 1e-4 and TOP[1] == 887, TOP

ALT = ("For n from 0 to 1000, the staircase theta(n), the logarithm of the product of the primes up to n, rises to "
       "about 956. The dashed line y = n lies just above it, and the line y = n log 4 lies well above both.")


@figure("t1-cheb-primorial", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, N + 10, 0, 1450, xlabel="n", ylabel="", xticks=[200, 400, 600, 800, 1000],
           yticks=[500, 1000], over=40)
    pts, prev = [(0, 0)], 0.0
    for p in PRIMES:
        pts += [(p, prev), (p, prev + math.log(p))]
        prev += math.log(p)
    pts.append((N, prev))
    c.path(pts, color="ink", width=0.7)
    c.segment((0, 0), (N, N), color="series1", width=0.7, dash="dashed")
    c.segment((0, 0), (N, N * math.log(4)), color="series2", width=0.8)
    c.label((N, prev), r"\theta(n)", pos="below right", size="scriptsize")
    c.label((N, N), "y = n", pos="right", size="scriptsize", color="series1")
    c.label((N, N * math.log(4)), r"y = n \log 4", pos="right", size="scriptsize", color="series2")
