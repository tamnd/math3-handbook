"""A15, Chapter 1, fig:prim-giant. The share of the elements with a cycle of a prime length p, n/2 < p <= n - 3.

The program computes the share for 8 <= n <= 200 and checks the smallest and the largest value that the text uses."""

import math

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(2, 200) if all(p % q for q in range(2, math.isqrt(p) + 1))]
BETA = {n: sum(1 / p for p in PRIMES if n < 2 * p and p <= n - 3) for n in range(8, 201)}
LOW = min(BETA.values())
assert abs(LOW - 1 / 11) < 1e-12 and LOW > 0.09 and [n for n in BETA if BETA[n] < LOW + 1e-9] == [14, 15]
HIGH = max(BETA.values())
assert abs(HIGH - 0.2267) < 5e-5 and [n for n in BETA if BETA[n] > HIGH - 1e-9] == [20, 21]
K = 400     # a unit of the picture is one step of n, and the share is K times as high

ALT = ("Points for the numbers n from 8 to 200 on the horizontal axis and the share on the vertical axis from 0 to 0.35. The points "
       "jump between 0.09 and 0.23 for small n and stay between 0.12 and 0.15 for n above 150. The dashed curve falls from 0.33 at n = 8 "
       "to 0.13 at n = 200.")


@figure("a15-prim-giant", size=(FULL, 2.4), alt=ALT)
def giant(c):
    ys = [0.1, 0.2, 0.3]
    c.axes(0, 200, 0, 0.34 * K, xlabel="n", ylabel=r"\beta(n)", xticks=[50, 100, 150, 200], yticks=[K * y for y in ys],
           yticklabels=[str(y) for y in ys], grid=True, over=6)
    c.curve([(n, K * math.log(2) / math.log(n)) for n in range(8, 201, 2)], color="accent", dash="dashed", width=1.2)
    for n, b in BETA.items():
        c.point((n, K * b), r=1.1)
