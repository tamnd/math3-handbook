"""N16, Chapter 3, fig:bkh-speed. The size of the averages for two rotations and for coin tosses.

For N = 2^k with k up to 18 the program takes the largest |A_n f| with N <= n < 2N. The rotation is by the golden
number a = 0.618..., it starts at 0, and f = 1_[0,l) - l with l = a or l = 1/2. The third curve is for fair coin tosses
with the values -1/2 and 1/2. The program asserts that the sums stay below 0.6181 for l = a, that they stay below 4 for
l = 1/2, and that the coin tosses stay below the bound of the iterated logarithm with the factor 1.5.
"""

import math
import random

from mhb.figlib import FULL, figure

GOLD, K = (math.sqrt(5) - 1) / 2, 19
TOP = 2 ** K


def envelope(values):
    out, s, worst, top, n = [], 0.0, 0.0, 0.0, 0
    for v in values:
        n += 1
        s += v
        top = max(top, abs(s))
        worst = max(worst, abs(s) / n)
        if n + 1 == 2 ** (len(out) + 1):
            out.append(worst)
            worst = 0.0
    return out, top


def rotation(length):
    return ((n * GOLD % 1 < length) - length for n in range(TOP - 1))


def tosses(seed):
    rng = random.Random(seed)
    return (rng.getrandbits(1) - 0.5 for _ in range(TOP - 1))


(FAST, top1), (HALF, top2), (COIN, _) = envelope(rotation(GOLD)), envelope(rotation(0.5)), envelope(tosses(1))
assert len(FAST) == len(HALF) == len(COIN) == K
assert top1 < 0.6181 and top2 < 4
assert all(y < 1.5 * math.sqrt(math.log(math.log(2 ** k)) / 2 ** (k + 1)) for k, y in enumerate(COIN) if k >= 4)

ALT = ("Three curves that go down on logarithmic scales, for N from 1 to 262144. The lowest one, for the interval of "
       "length alpha, follows a dashed line of slope -1. The curve for the interval of length one half is a little "
       "above it. The curve for the coin tosses follows a dashed line of slope -1/2 far above them.")


@figure("n16-bkh-speed", size=(FULL, 2.7), aspect="auto", alt=ALT)
def speed(c):
    lo, hi, right = -6.2, 0.5, 5.8
    c.axes(0, right, lo, hi, xlabel="N", ylabel=r"\max_{N \le n < 2N} |A_n f|", origin=(0, lo),
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.0)
    c.segment((0, 0), (5.5, -2.75), color="muted", width=0.7, dash="dashed")
    c.segment((0, -0.5), (5.5, -6), color="muted", width=0.7, dash="dashed")
    for run, color in ((COIN, "muted"), (HALF, "ink"), (FAST, "accent")):
        pts = [(k * math.log10(2), math.log10(y)) for k, y in enumerate(run)]
        c.polyline(pts, color=color, width=0.9)
        for p in pts:
            c.point(p, color=color, r=1.2)
    c.text((4.3, -2.5), "coin tosses", pos="below", size="scriptsize", gap=3)
    c.text((4.3, -3.9), "length 1/2", pos="above right", size="scriptsize", gap=1)
    c.text((3.2, -3.85), "length $\\alpha$", pos="below left", size="scriptsize", color="accent", gap=2)
