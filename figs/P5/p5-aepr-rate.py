"""P5, Chapter 4, fig:aepr-rate. H(X_n | X^(n-1)) and (1/n) H(X^n) for a stationary chain with two states.

The program computes both sequences from the probabilities of all words of length n, for n up to 12, and beyond this
from the chain rule. It checks the values of the text.
"""

import itertools
import math

from mhb.figlib import FULL, figure

P = ((0.9, 0.1), (0.4, 0.6))
PI = (0.8, 0.2)
assert all(abs(sum(PI[x] * P[x][y] for x in (0, 1)) - PI[y]) < 1e-12 for y in (0, 1))
LAST = 20


def words(n):
    """The entropy of the word X^n, as a sum over all words."""
    total = 0.0
    for w in itertools.product((0, 1), repeat=n):
        q = PI[w[0]] * math.prod(P[x][y] for x, y in zip(w, w[1:]))
        total -= q * math.log2(q)
    return total


BLOCK = [0.0] + [words(n) for n in range(1, 13)]
NEXT = [b - a for a, b in zip(BLOCK, BLOCK[1:])]
RATE = NEXT[1]
assert all(abs(x - RATE) < 1e-9 for x in NEXT[1:]) and abs(RATE - 0.569) < 5e-4
NEXT += [RATE] * (LAST - len(NEXT))
MEAN = [sum(NEXT[:n]) / n for n in range(1, LAST + 1)]
assert all(abs(MEAN[n - 1] - v) < 5e-4 for n, v in ((1, 0.722), (5, 0.600), (20, 0.577)))
assert all(m > x for m, x in zip(MEAN[1:], NEXT[1:]))

ALT = ("Points over n = 1 to 20. The first filled point is at 0.722, and all other filled points lie on a dashed "
       "horizontal line at 0.569. The rings start at the same place as the first point and fall slowly toward the "
       "line, and at n = 20 they are at 0.577.")


@figure("p5-aepr-rate", size=(FULL, 2.2), aspect="auto", alt=ALT)
def rate(c):
    c.axes(0, 20.5, 0.5, 0.75, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[0.569, 0.722],
           origin=(0, 0.5), over=0.012, zero="")
    c.segment((0, RATE), (20.5, RATE), color="ink", width=0.7, dash="dashed")
    for n in range(1, LAST + 1):
        c.point((n, MEAN[n - 1]), color="ink", hollow=True, r=3.4 if n == 1 else 2.2)
        c.point((n, NEXT[n - 1]), color="accent", r=1.7)
