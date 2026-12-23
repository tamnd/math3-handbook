"""N16, Chapter 3, fig:bkh-kingman. The growth rate of five random products of Fibonacci matrices.

Each step multiplies from the left by [[1, 1], [1, 0]] or [[1, -1], [1, 0]] with a fair coin toss and scales the
product. The program asserts that the five rates at n = 10^5 are within 0.004 of 0.12397, the value of Viswanath, and
checks the scaled product against exact integers for the first 60 steps.
"""

import math
import random

from mhb.figlib import FULL, figure

N, LAMBDA = 10 ** 5, math.log(1.13198824)
KEEP = {round(10 ** (k / 60)) for k in range(301)}
assert abs(LAMBDA - 0.1239755) < 1e-7


def norm(a, b, c, d):
    p, q = a * a + b * b + c * c + d * d, a * d - b * c
    return math.sqrt((p + math.sqrt(max(p * p - 4 * q * q, 0.0))) / 2)


def rates(seed):
    rng, out = random.Random(seed), []
    a, b, c, d, log = 1.0, 0.0, 0.0, 1.0, 0.0
    ea, eb, ec, ed = 1, 0, 0, 1
    for n in range(1, N + 1):
        s = 1 if rng.getrandbits(1) else -1
        a, b, c, d = a + s * c, b + s * d, a, b
        if n <= 60:
            ea, eb, ec, ed = ea + s * ec, eb + s * ed, ea, eb
        r = max(abs(a), abs(b), abs(c), abs(d))
        a, b, c, d, log = a / r, b / r, c / r, d / r, log + math.log(r)
        if n in KEEP:
            rate = (log + math.log(norm(a, b, c, d))) / n
            assert n > 60 or abs(rate - math.log(norm(ea, eb, ec, ed)) / n) < 1e-9
            out.append((math.log10(n), rate))
    return out


RUNS = [rates(seed) for seed in range(1, 6)]
assert all(abs(run[-1][1] - LAMBDA) < 0.004 for run in RUNS)
assert all(-1e-9 < y < 0.5 for run in RUNS for _, y in run)

ALT = ("Five curves against n from 1 to 100000 on a logarithmic scale. All start at 0.48. They swing between 0 and "
       "0.4 for small n and come close to the dashed line at 0.124 for large n.")


@figure("n16-bkh-kingman", size=(FULL, 2.4), aspect="auto", alt=ALT)
def kingman(c):
    c.axes(0, 5.2, 0, 0.5, xlabel="n", ylabel=r"\frac1n \log \lVert M^{(n)} \rVert", xticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"], yticks=[LAMBDA, 0.25, 0.5],
           yticklabels=[r"\lambda", "0.25", "0.5"], over=0.0)
    for k, run in enumerate(RUNS):
        c.polyline(run, color="accent" if k % 2 == 0 else "muted", width=0.8)
    c.segment((0, LAMBDA), (5, LAMBDA), color="ink", width=0.8, dash="dashed")
