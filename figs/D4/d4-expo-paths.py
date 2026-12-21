"""D4, Chapter 7, fig:expo-paths. Paths of the vertex exposure martingale of the chromatic number of G(6, 1/2).

The method: the program finds the chromatic number of each of the 2^15 graphs on the vertices 0, ..., 5, by trying
1, 2, ... colors with backtracking. The pairs come in the order 01, 02, 12, 03, 13, 23, ..., so the first C(i, 2)
pairs are the pairs inside the first i vertices. Averaging out the last pairs gives the exact conditional means:
Y_i is the mean of chi over the graphs that agree with the given graph inside the first i vertices. It draws 20
graphs with Python's random.Random(11) and plots Y_1, ..., Y_6 for each. The program checks that Y_1 = E chi =
98513/32768, that each step moves by at most 1, that the 20 end values lie in {2, 3, 4}, and that the law of chi
over all graphs takes the values 1 to 6 on 1, 5176, 22377, 5042, 171 and 1 graphs. The 20 paths end at 2,
3 and 4 on 4, 11 and 5 graphs.
"""

import random
from collections import Counter
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 6
PAIRS = [(u, v) for v in range(1, N) for u in range(v)]
M = len(PAIRS)


def chromatic(x):
    adj = [0] * N
    for j, (u, v) in enumerate(PAIRS):
        if x >> j & 1:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    for k in range(1, N + 1):
        col = [-1] * N

        def place(v):
            if v == N:
                return True
            for c in range(k):
                if all(col[u] != c for u in range(v) if adj[v] >> u & 1):
                    col[v] = c
                    if place(v + 1):
                        return True
            col[v] = -1
            return False

        if place(0):
            return k


MEAN = {M: [Fraction(chromatic(x)) for x in range(1 << M)]}
for i in range(M - 1, -1, -1):
    MEAN[i] = [(MEAN[i + 1][x] + MEAN[i + 1][x + (1 << i)]) / 2 for x in range(1 << i)]
LAW = Counter(int(v) for v in MEAN[M])
STEPS = [i * (i - 1) // 2 for i in range(1, N + 1)]  # the edge counts at the vertices 1, ..., 6
assert MEAN[0][0] == Fraction(98513, 32768)
assert [LAW[k] for k in range(1, 7)] == [1, 5176, 22377, 5042, 171, 1]

rng = random.Random(11)
PATHS = []
for _ in range(20):
    g = sum(1 << j for j in range(M) if rng.random() < 0.5)
    PATHS.append([float(MEAN[s][g & ((1 << s) - 1)]) for s in STEPS])
for path in PATHS:
    assert all(abs(b - a) <= 1 for a, b in zip(path, path[1:]))
assert {path[-1] for path in PATHS} <= {2, 3, 4}
ENDS = Counter(int(path[-1]) for path in PATHS)
assert [ENDS[2], ENDS[3], ENDS[4]] == [4, 11, 5]

ALT = ("Twenty paths of the vertex exposure martingale of the chromatic number of G(6, 1/2), over the vertices 1 to "
       "6. All start at the mean 98513/32768, about %.2f, and each step moves by at most 1. Of the 20 paths %d end at "
       "2, %d at 3 and %d at 4. Over all graphs on 6 vertices the chromatic number takes the values 1 to 6 on %s "
       "graphs." % (float(MEAN[0][0]), ENDS[2], ENDS[3], ENDS[4], ", ".join(str(LAW[k]) for k in range(1, 7))))


@figure("d4-expo-paths", size=(FULL, 2.3), aspect="auto", alt=ALT)
def paths(c):
    c.axes(1, 6.3, 1.5, 4.5, xlabel="i", ylabel="Y_i", xticks=range(1, 7), yticks=[2, 3, 4], origin=(1, 1.5),
           zero="")
    c.segment((1, float(MEAN[0][0])), (6, float(MEAN[0][0])), color="muted", width=0.5, dash="dashed")
    c.label((6, float(MEAN[0][0])), r"\mathbb{E}\,\chi", pos="right", size="footnotesize")
    for path in PATHS:
        c.path(list(zip(range(1, 7), path)), color="accent", width=0.6)
    for path in PATHS:
        c.point((6, path[-1]), color="accent", r=1.2)
