"""D4, Chapter 7, fig:expo-lis-law. The law of L_n for n = 10^4 against the window of thm:expo-lis.

The method: the program draws 500 lists of 10^4 uniform values from one Python random.Random(12) and finds the
length L of a longest increasing subsequence of each by patience sorting. It plots the fraction of lists with each
length. The sample median is 192 (the 250th and the 251st values are both 192), the sample mean 192.316 and the
sample standard deviation 4.37; the lengths run from 181 to 205. The theorem bounds P(|L_n - m_n| >= s n^(1/4)) by
4 exp(-s^2/16) for s <= n^(1/4) = 10; this is 0.1 at s = 4 sqrt(ln 40) = 7.683, a window of half width 76.83
around the median. The program checks all these numbers.
"""

import bisect
import math
import random
from collections import Counter

from mhb.figlib import FULL, figure

N, SAMPLES = 10 ** 4, 500
rng = random.Random(12)


def longest():
    tops = []
    for _ in range(N):
        x = rng.random()
        k = bisect.bisect_left(tops, x)
        if k == len(tops):
            tops.append(x)
        else:
            tops[k] = x
    return len(tops)


S = sorted(longest() for _ in range(SAMPLES))
LAW = Counter(S)
MEDIAN, MEAN = S[SAMPLES // 2], sum(S) / SAMPLES
SD = math.sqrt(sum((x - MEAN) ** 2 for x in S) / (SAMPLES - 1))
S_LEVEL = 4 * math.sqrt(math.log(40))
HALF_WIDTH = S_LEVEL * N ** 0.25
assert S[SAMPLES // 2 - 1] == MEDIAN == 192 and round(MEAN, 3) == 192.316 and round(SD, 2) == 4.37
assert (S[0], S[-1]) == (181, 205)
assert round(S_LEVEL, 3) == 7.683 and round(HALF_WIDTH, 2) == 76.83
assert abs(4 * math.exp(-S_LEVEL ** 2 / 16) - 0.1) < 1e-12

ALT = ("A bar chart of the length of a longest increasing subsequence of 500 random lists of 10^4 values. The "
       "lengths run from 181 to 205, with median 192 and mean 192.316, close to 2 sqrt(10^4) = 200, which a "
       "dashed line marks. A bracket marks the window from 115.17 to 268.83, outside which the theorem allows probability at "
       "most 0.1; the bars fill a small part of it.")


@figure("d4-expo-lis-law", size=(FULL, 2.2), aspect="auto", alt=ALT)
def lis_law(c):
    c.axes(100, 285, 0, 1.25, xlabel="L", ylabel="", xticks=[120, 160, 192, 240, 280], yticks=(), origin=(100, 0),
           zero="")
    for k, count in LAW.items():
        h = count / SAMPLES / 0.12
        c.region([(k - 0.45, 0), (k + 0.45, 0), (k + 0.45, h), (k - 0.45, h)], color="series1", edge="series1",
                 width=0.3)
    c.segment((200, 0), (200, 0.62), color="muted", width=0.5, dash="dashed")
    c.label((200, 0.62), r"2\sqrt{n}", pos="above", size="footnotesize")
    c.brace((MEDIAN + HALF_WIDTH, 1.1), (MEDIAN - HALF_WIDTH, 1.1), label=r"m \pm 76.83", size="footnotesize")
