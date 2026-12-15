"""D11, Chapter 11, fig:cons-greedy. A greedy method that works and one that fails.

Left: the greedy method writes 7/15 as 1/3 + 1/8 + 1/120. The top bar has length 1 with 7/15 shaded; below it, the
three unit fractions laid end to end fill the same length (the last one is a sliver). Right: coins of values 1, 3
and 4 and the amount 6. Greedy takes the largest coin that fits and uses three coins, 4 + 1 + 1; two coins, 3 + 3,
are enough. The method: the program runs the greedy method with exact fractions, checks the sum, and finds the least
number of coins by trying all choices.
"""

import itertools
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint


def egyptian(r):
    out = []
    while r > 0:
        n = -(-r.denominator // r.numerator)
        out.append(n)
        r -= Fr(1, n)
    return out


X = Fr(7, 15)
DENS = egyptian(X)
assert DENS == [3, 8, 120] and sum(Fr(1, n) for n in DENS) == X

COINS, AMOUNT = (1, 3, 4), 6


def greedy_coins(a):
    out = []
    for c in sorted(COINS, reverse=True):
        while a >= c:
            out.append(c)
            a -= c
    return out


G = greedy_coins(AMOUNT)
BEST = min((p for k in range(1, AMOUNT + 1) for p in itertools.combinations_with_replacement(COINS, k)
            if sum(p) == AMOUNT), key=len)
assert G == [4, 1, 1] and sorted(BEST) == [3, 3]

W = 6.0  # the length of the unit bar

ALT = ("Left: a long bar of length 1 with its first 7/15 shaded. Under it three pieces end to end, of lengths 1/3, "
       "1/8 and a thin 1/120, which together match the shaded part. Right: two rows of coins. The top row, marked "
       "greedy, has coins 4, 1, 1. The bottom row, marked best, has coins 3, 3.")


@figure("d11-cons-greedy", size=(FULL, 1.5), panels=2, alt=ALT, ratios=(1.6, 1.0), share=False)
def greedy_fig(left, right):
    h = 0.42
    left.polygon([(0, 1), (W, 1), (W, 1 + h), (0, 1 + h)], color="ink", width=0.6)
    left.polygon([(0, 1), (W * float(X), 1), (W * float(X), 1 + h), (0, 1 + h)], fill=tint("accent", 0.7),
                 color="ink", width=0.6)
    left.label((W * float(X) / 2, 1 + h / 2), r"7/15", pos="center", size="footnotesize")
    left.label((W, 1 + h / 2), r"1", pos="right", size="footnotesize")
    x = 0.0
    for n in DENS:
        w = W / n
        left.polygon([(x, 0.2), (x + w, 0.2), (x + w, 0.2 + h), (x, 0.2 + h)], fill=tint("accent", 0.88),
                     color="ink", width=0.6)
        if n < 100:
            left.label((x + w / 2, 0.2 + h / 2), rf"1/{n}", pos="center", size="footnotesize")
        else:
            left.label((x + w, 0.2), rf"1/{n}", pos="below right", size="scriptsize")
        x += w
    left.segment((W * float(X), 0.0), (W * float(X), 1.6), color="muted", width=0.4, dash="dashed")
    for row, (name, coins) in enumerate((("greedy", G), ("best", sorted(BEST)))):
        y = 1.2 - row * 0.85
        right.text((-0.2, y), name, pos="left")
        for k, c in enumerate(coins):
            p = (0.3 + k * 0.75, y)
            right.circle(p, 0.3, color="ink", width=0.7, fill=tint("accent", 0.85))
            right.label(p, str(c), pos="center", size="footnotesize")
