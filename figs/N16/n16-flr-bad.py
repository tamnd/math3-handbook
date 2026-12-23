"""N16, Chapter 12, fig:flr-bad. Intervals F_n with [log2 n] + 1 points, one after the other from 0 on, and averages
of 200000 fair coins over them.

The rule, fixed before the run: SplitMix64 with the seed 12, the number of the chapter; the coin x_u is the top bit of
the number with the index u. All intervals inside [0, 200000) are used. Averages that would be drawn less than 1/12 of a
doubling of n from each other at the same height are drawn once. The program asserts the values of n in the caption.
"""

import math

from mhb.figlib import FULL, figure

MASK = (1 << 64) - 1


def splitmix(seed):
    s = seed
    while True:
        s = (s + 0x9E3779B97F4A7C15) & MASK
        z = s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        yield z ^ (z >> 31)


g = splitmix(12)
COIN = [next(g) >> 63 for _ in range(200000)]
START, LENGTH, MEAN = [], [], []
c, n = 0, 1
while c + n.bit_length() <= len(COIN):
    k = n.bit_length()
    START.append(c)
    LENGTH.append(k)
    MEAN.append(sum(COIN[c:c + k]) / k)
    c, n = c + k, n + 1
COUNT = len(MEAN)
ONES = [i + 1 for i, m in enumerate(MEAN) if m == 1]
ZEROS = [i + 1 for i, m in enumerate(MEAN) if m == 0]
assert COUNT == 15454 and START[:8] == [0, 1, 3, 5, 8, 11, 14, 17]
assert ONES == [1, 3, 8, 12, 132, 470, 489, 4053] and ZEROS == [10, 20, 34, 463, 1929, 14717]
SEEN = {}
for i, m in enumerate(MEAN):
    if 0 < m < 1:
        x = math.log2(i + 1)
        SEEN.setdefault((round(x * 12), LENGTH[i], round(m * LENGTH[i])), (x, m))

ROWS = 12
ALT = ("Left, twelve short rows of dots that go up like a staircase. The rows have 1, 2, 2, 3, 3, 3, 3 and then five "
       "times 4 dots. Right, small dots over n from 1 to 15454 on a scale where equal steps double n. For each "
       "length of the intervals they lie on level lines between 0 and 1. Large dots mark the averages 1 and 0.")


@figure("n16-flr-bad", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", ratios=(0.8, 1.2), alt=ALT)
def bad(left, right):
    end = START[ROWS - 1] + LENGTH[ROWS - 1]
    left.axes(0, end + 1, 0, ROWS + 0.8, xlabel="u", ylabel="n", xticks=[10, 20, 30], xticklabels=["10", "20", "30"],
              yticks=[1, 4, 8, 12], yticklabels=["1", "4", "8", "12"], over=0.0)
    for i in range(ROWS):
        u, k = START[i], LENGTH[i]
        if k > 1:
            left.segment((u, i + 1), (u + k - 1, i + 1), color="accent", width=0.7)
        for j in range(k):
            left.point((u + j, i + 1), color="accent", r=1.5)
    right.axes(0, 14.4, 0, 1.1, xlabel="n", ylabel="", xticks=[2, 5, 8, 11, 14],
               xticklabels=["4", "32", "256", "2048", "16384"], yticks=[0.5, 1], yticklabels=["0.5", "1"], over=0.0)
    right.points(list(SEEN.values()), color="muted", r=0.8)
    for group, h in ((ONES, 1), (ZEROS, 0)):
        for m in group:
            right.point((math.log2(m), h), color="accent", r=2.0)
