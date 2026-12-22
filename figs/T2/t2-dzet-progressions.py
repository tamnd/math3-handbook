"""T2, Chapter 10, fig:dzet-progressions. The primes below 10000 in the eight classes modulo 20.

The program checks that 1227 primes other than 2 and 5 are below 10000, and that the eight counts are within 8 of the mean.
"""

import math
from collections import Counter

from mhb.figlib import figure

LIMIT, M = 10000, 20
PRIMES = [p for p in range(2, LIMIT) if all(p % q for q in range(2, math.isqrt(p) + 1))]
CLASSES = [a for a in range(1, M) if math.gcd(a, M) == 1]
COUNT = Counter(p % M for p in PRIMES if p not in (2, 5))
MEAN = 1227 / 8
assert len(PRIMES) == 1229 and sum(COUNT.values()) == 1227
assert CLASSES == [1, 3, 7, 9, 11, 13, 17, 19] and set(COUNT) == set(CLASSES)
assert max(abs(COUNT[a] - MEAN) for a in CLASSES) < 8

ALT = ("Eight bars of almost equal height for the classes 1, 3, 7, 9, 11, 13, 17 and 19. Their heights are "
       + ", ".join(str(COUNT[a]) for a in CLASSES) + ". A dashed line marks the mean 153.4.")


@figure("t2-dzet-progressions", size=(4.55, 2.4), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, 8.6, 0, 180, xlabel=r"p \bmod 20", ylabel="", xticks=(), yticks=(50, 100, 150), over=0.25)
    for i, a in enumerate(CLASSES):
        x = i + 0.7
        c.polygon([(x - 0.32, 0), (x + 0.32, 0), (x + 0.32, COUNT[a]), (x - 0.32, COUNT[a])], fill="accent!35",
                  color="accent", width=0.6)
        c.label((x, 0), str(a), pos="below", size="footnotesize")
        c.label((x, COUNT[a] / 2), str(COUNT[a]), pos="center", size="footnotesize")
    c.segment((0, MEAN), (8.5, MEAN), color="ink", width=0.8, dash="dashed")
