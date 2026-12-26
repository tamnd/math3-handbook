"""P5, Chapter 4, fig:aepr-paths. Twenty sequences of tosses with the chance 0.1, and (1/n) log 1/p(X^n) for each.

The sequences come from a random number generator with a fixed start, so the picture is always the same. The program
checks that all values at n = 2000 lie between 0.432 and 0.508, and that the mean of the logarithm of one letter is the
entropy 0.469.
"""

import math
import random

from mhb.figlib import FULL, figure

ONE, ZERO = math.log2(10), -math.log2(0.9)
H = 0.1 * ONE + 0.9 * ZERO
FIRST, LAST = 10, 2000
assert abs(H - 0.469) < 5e-4

rng = random.Random(7)
PATHS = []
for _ in range(20):
    total, path = 0.0, []
    for n in range(1, LAST + 1):
        total += ONE if rng.random() < 0.1 else ZERO
        path.append((n, total / n))
    PATHS.append(path)
END = sorted(path[-1][1] for path in PATHS)
assert 0.432 < END[0] < 0.433 and 0.507 < END[-1] < 0.508
TOP = 1.5
assert max(v for path in PATHS for n, v in path if n >= FIRST) < TOP


def thin(path):
    """All steps while n is small, and then fewer and fewer points."""
    keep, n = [], FIRST
    while n < LAST:
        keep.append(path[n - 1])
        n += max(1, n // 60)
    return [*keep, path[-1]]


ALT = ("Twenty thin lines over the axis from n = 10 to n = 2000. At the left the lines lie anywhere between 0.15 and "
       "1.5. They come closer to each other as n grows, and at the right they all lie close to a dashed horizontal "
       "line at 0.469.")


@figure("p5-aepr-paths", size=(FULL, 2.4), aspect="auto", alt=ALT)
def paths(c):
    c.axes(0, 2080, 0, TOP, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.469, 1], over=0.05,
           origin=(0, 0))
    for i, path in enumerate(PATHS):
        c.curve(thin(path), color="accent" if i % 2 else "muted", width=0.5)
    c.segment((0, H), (2000, H), color="ink", width=1.0, dash="dashed")
