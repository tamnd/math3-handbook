"""D1, Chapter 4, fig:monotone-subsequence. A random permutation of 1, ..., 60 and a longest increasing subsequence.

The permutation pi is drawn as the 60 points (i, pi(i)). A longest increasing subsequence is joined by a solid line
in one colour and a longest decreasing one by a dashed line. The method: the program draws the permutation
with a fixed seed, finds a longest increasing subsequence by patience sorting with back links, checks its length
against the O(n^2) rule, does the same for the decreasing one by reversing the order, and checks that the product of
the two lengths is at least 60, as the Erdos-Szekeres theorem demands.
"""

import random
from bisect import bisect_left
from math import sqrt

from mhb.figlib import FULL, figure

N = 60
PI = list(range(1, N + 1))
random.Random(2026).shuffle(PI)


def patience(a):
    tops, back = [], [-1] * len(a)
    for i, x in enumerate(a):
        j = bisect_left([a[t] for t in tops], x)
        if j == len(tops):
            tops.append(i)
        else:
            tops[j] = i
        back[i] = tops[j - 1] if j > 0 else -1
    out, i = [], tops[-1]
    while i != -1:
        out.append(i)
        i = back[i]
    return out[::-1]


def brute(a):
    up = [1] * len(a)
    for i in range(len(a)):
        for j in range(i):
            if a[j] < a[i]:
                up[i] = max(up[i], up[j] + 1)
    return max(up)


INC = patience(PI)
DEC = patience([-x for x in PI])
assert len(INC) == brute(PI) and len(DEC) == brute([-x for x in PI])
assert all(PI[i] < PI[j] for i, j in zip(INC, INC[1:])) and all(PI[i] > PI[j] for i, j in zip(DEC, DEC[1:]))
assert len(INC) * len(DEC) >= N
L_INC, L_DEC = len(INC), len(DEC)

ALT = (f"A scatter plot of 60 dots, a random permutation of 1 to 60. A coloured line joins {L_INC} dots that rise "
       f"from left to right, a longest increasing subsequence, and a dashed line joins {L_DEC} dots that fall, a "
       f"longest decreasing subsequence. For comparison 2 times the square root of 60 is about {2 * sqrt(N):.1f}.")

U = 0.04


@figure("d1-monotone-subsequence", size=(FULL * 0.6, 2.8), alt=ALT)
def monotone(c):
    c.polygon([(0, 0), ((N + 1) * U, 0), ((N + 1) * U, (N + 1) * U), (0, (N + 1) * U)], color="muted", width=0.5)
    c.path([((i + 1) * U, PI[i] * U) for i in INC], color="series1", width=1.3)
    c.path([((i + 1) * U, PI[i] * U) for i in DEC], color="series2", width=1.1, dash="dashed")
    for i, x in enumerate(PI):
        hot = i in INC
        c.point(((i + 1) * U, x * U), r=1.9 if hot else 1.4,
                color="series1" if hot else ("series2" if i in DEC else "muted"))
    c.label(((N + 1) * U, 0), "i", pos="below", size="footnotesize")
    c.label((0, (N + 1) * U), r"\pi(i)", pos="left", size="footnotesize")
