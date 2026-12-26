"""P5, Chapter 4, fig:aepr-mixture. Sixteen sequences from a mixture of the coins with the chances 0.1 and 0.5.

One of the two coins is chosen with equal chances, and then all tosses are made with it. The lines show
(1/n) log 1/p(X^n), where p is the law of the mixture. The random numbers have a fixed start. The program checks that
both coins occur at least five times, and that the last values are close to 0.469 or to 1.
"""

import math
import random

from mhb.figlib import FULL, figure

FIRST, LAST = 10, 2000
H = -0.1 * math.log2(0.1) - 0.9 * math.log2(0.9)
RATE = (H + 1) / 2
assert abs(RATE - 0.734) < 6e-4


def exponent(n, k):
    """(1/n) log 1/p(x^n) for a word of n bits with k ones."""
    a, b = k * math.log2(0.1) + (n - k) * math.log2(0.9), -n
    top = max(a, b)
    return (1 - top - math.log2(2**(a - top) + 2**(b - top))) / n


rng = random.Random(3)
PATHS = []
for _ in range(16):
    coin = 0.1 if rng.random() < 0.5 else 0.5
    ones, path = 0, []
    for n in range(1, LAST + 1):
        ones += rng.random() < coin
        path.append((n, exponent(n, ones)))
    PATHS.append((coin, path))
assert min(sum(coin == a for coin, _ in PATHS) for a in (0.1, 0.5)) >= 5
assert all(abs(path[-1][1] - (H if coin == 0.1 else 1)) < 0.06 for coin, path in PATHS)
assert max(v for _, path in PATHS for n, v in path if n >= FIRST) < 1.15


def thin(path):
    keep, n = [], FIRST
    while n < LAST:
        keep.append(path[n - 1])
        n += max(1, n // 60)
    return [*keep, path[-1]]


ALT = ("Sixteen thin lines over the axis from n = 10 to n = 2000. The lines of one group lie on each other. They "
       "fall from 1.1 and soon run along the height 1. The lines of the other group are spread between 0.15 and 1.05 at "
       "the left, and they come closer and closer to the height 0.469. A dashed horizontal line at 0.734 lies between "
       "the groups, and at the right no line is near it.")


@figure("p5-aepr-mixture", size=(FULL, 2.4), aspect="auto", alt=ALT)
def mixture(c):
    c.axes(0, 2080, 0, 1.15, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.469, 0.734, 1],
           over=0.05)
    for coin, path in PATHS:
        c.curve(thin(path), color="accent" if coin == 0.1 else "ink", width=0.5)
    c.segment((0, RATE), (2000, RATE), color="ink", width=1.0, dash="dashed")
