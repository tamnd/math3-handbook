"""D4, Chapter 7, fig:expo-lis. A random permutation of 50 with a longest increasing subsequence marked.

The method: the program shuffles 1, ..., 50 with Python's random.Random(13) and plots the points (i, sigma(i)). It
finds a longest increasing subsequence by patience sorting with a link from each value to the top of the pile on its
left, and checks it against the quadratic dynamic program. It checks that the length is 12, against
2 sqrt(50) = 14.14, and that the marked points increase.
"""

import bisect
import math
import random

from mhb.figlib import FULL, figure

N = 50
SIGMA = list(range(1, N + 1))
random.Random(13).shuffle(SIGMA)


def longest(a):
    tops, top_index, link = [], [], [None] * len(a)
    for i, x in enumerate(a):
        k = bisect.bisect_left(tops, x)
        link[i] = top_index[k - 1] if k > 0 else None
        if k == len(tops):
            tops.append(x)
            top_index.append(i)
        else:
            tops[k], top_index[k] = x, i
    out, i = [], top_index[-1]
    while i is not None:
        out.append(i)
        i = link[i]
    return out[::-1]


LIS = longest(SIGMA)
best = [1] * N
for i in range(N):
    for j in range(i):
        if SIGMA[j] < SIGMA[i]:
            best[i] = max(best[i], best[j] + 1)
assert len(LIS) == max(best) == 12 and round(2 * math.sqrt(N), 2) == 14.14
assert all(SIGMA[a] < SIGMA[b] for a, b in zip(LIS, LIS[1:]))

ALT = ("The 50 points (i, sigma(i)) of a random permutation sigma of 1 to 50. Twelve of them, at the positions " +
       ", ".join(str(i + 1) for i in LIS) + ", are joined by a rising path: a longest increasing subsequence, of "
       "length 12. For comparison 2 sqrt(50) is about 14.14.")


@figure("d4-expo-lis", size=(FULL, 2.4), aspect="auto", alt=ALT)
def lis(c):
    c.axes(0, 51, 0, 51, xlabel="i", ylabel=r"\sigma(i)", xticks=[10, 20, 30, 40, 50], yticks=[10, 20, 30, 40, 50])
    for i, v in enumerate(SIGMA):
        if i not in LIS:
            c.point((i + 1, v), color="muted", r=1.2)
    c.path([(i + 1, SIGMA[i]) for i in LIS], color="accent", width=0.9)
    for i in LIS:
        c.point((i + 1, SIGMA[i]), color="accent", r=1.8)
