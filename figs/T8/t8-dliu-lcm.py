"""T8, Chapter 3, fig:dliu-lcm. The values log lcm(1, ..., n)/n for n <= 400, with the two constants of Chebyshev.

The program adds log p for each power of a prime p, checks the sum against the least common multiple for n <= 60, and checks
that the largest value for n <= 400 is 1.0388... at n = 113.
"""

from math import lcm, log

from mhb.figlib import FULL, figure

LAST = 400
A = log(2) / 2 + log(3) / 3 + log(5) / 5 - log(30) / 30
B = 6 * A / 5
assert 0.92129 < A < 0.9213 and 1.10555 < B < 1.1056


def step(n):
    p = next(d for d in range(2, n + 1) if n % d == 0)
    while n % p == 0:
        n //= p
    return log(p) if n == 1 else 0.0


PSI = [0.0, 0.0]
for n in range(2, LAST + 1):
    PSI.append(PSI[-1] + step(n))
for n in range(2, 61):
    assert abs(PSI[n] - log(lcm(*range(1, n + 1)))) < 1e-9
VALUE = {n: PSI[n] / n for n in range(1, LAST + 1)}
PEAK = max(VALUE, key=VALUE.get)
assert PEAK == 113 and 1.0388 < VALUE[PEAK] < 1.0389 and all(v < B for v in VALUE.values())

ALT = ("A jagged curve of the values log d_n divided by n for n up to 400. It rises from 0 to about 1 and then stays close to 1, "
       "between two dashed lines at 0.921 and 1.106, except for the small n. The highest point, at n = 113, is marked.")


@figure("t8-dliu-lcm", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-26, 455, -0.16, 1.32)
    c.axes(0, 412, 0, 1.25, xlabel="n", ylabel="\\tfrac1n\\log d_n", xticks=[100, 200, 300, 400], yticks=[0.5, 1],
           yticklabels=["0.5", "1"], over=0)
    for y, t in ((A, "0.921"), (B, "1.106")):
        c.segment((0, y), (400, y), color="series2", dash="dashed", width=0.8)
        c.label((404, y), t, pos="right", size="scriptsize", color="series2")
    c.path(list(VALUE.items()), color="series1", width=0.7)
    c.point((PEAK, VALUE[PEAK]), color="ink", r=1.3)
